# ═══════════════════════════════════════════════════════════
# ARCHIVO:    recuperacion.py
# FUNCIÓN:    Lógica de códigos de verificación y envío de correo
#             para el módulo "Recuperar contraseña"
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
import hashlib
import hmac
import logging
import math
import os
import secrets
import smtplib
import sqlite3

from flask import current_app, has_app_context
from werkzeug.security import generate_password_hash

from database.conexion import obtener_conexion
from database.config import CARPETA_RAIZ

logger = logging.getLogger(__name__)

VIGENCIA_CODIGO_MINUTOS = 10
VIGENCIA_VERIFICACION_MINUTOS = 15
MAX_INTENTOS_FALLIDOS = 5
ESPERA_REENVIO_SEGUNDOS = 60
TIEMPO_ESPERA_SMTP_SEGUNDOS = 10


def _cargar_entorno():
    """Carga variables desde .env en la raíz del proyecto sin sobrescribir las ya definidas."""
    ruta_env = os.path.join(CARPETA_RAIZ, '.env')
    if not os.path.isfile(ruta_env):
        return

    try:
        from dotenv import load_dotenv  # type: ignore
        load_dotenv(ruta_env, override=False)
        return
    except ImportError:
        pass

    with open(ruta_env, 'r', encoding='utf-8') as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea or linea.startswith('#') or '=' not in linea:
                continue
            clave, valor = linea.split('=', 1)
            clave = clave.strip()
            valor = valor.strip().strip('"').strip("'")
            if clave:
                os.environ.setdefault(clave, valor)


def _obtener_secret_key():
    """Obtiene la SECRET_KEY configurada en la aplicación Flask."""
    if has_app_context() and current_app.config.get('SECRET_KEY'):
        return current_app.config['SECRET_KEY']

    clave_entorno = os.environ.get('SECRET_KEY')
    if clave_entorno:
        return clave_entorno

    from app import app as aplicacion
    return aplicacion.secret_key


def generar_codigo():
    """Genera un código numérico criptográfico de 6 dígitos con ceros a la izquierda."""
    return f"{secrets.randbelow(1_000_000):06d}"


def hashear_codigo(id_cliente, codigo):
    """Calcula el HMAC-SHA256 del código vinculado al cliente usando la SECRET_KEY."""
    clave_secreta = _obtener_secret_key()
    if isinstance(clave_secreta, str):
        clave_bytes = clave_secreta.encode('utf-8')
    else:
        clave_bytes = bytes(clave_secreta)

    mensaje = f"{id_cliente}:{codigo}".encode('utf-8')
    return hmac.new(clave_bytes, mensaje, hashlib.sha256).hexdigest()


def crear_codigo(id_cliente):
    """Invalida códigos activos previos, crea uno nuevo en UTC y retorna el código en claro."""
    codigo = generar_codigo()
    codigo_hash = hashear_codigo(id_cliente, codigo)

    ahora_utc = datetime.now(timezone.utc)
    expiracion_utc = ahora_utc + timedelta(minutes=VIGENCIA_CODIGO_MINUTOS)

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            'UPDATE codigos_recuperacion SET usado = 1 WHERE id_cliente = ? AND usado = 0',
            (id_cliente,)
        )
        cursor.execute(
            '''
            INSERT INTO codigos_recuperacion (
                id_cliente, codigo_hash, fecha_creacion, fecha_expiracion
            ) VALUES (?, ?, ?, ?)
            ''',
            (id_cliente, codigo_hash, ahora_utc.isoformat(), expiracion_utc.isoformat())
        )
        conexion.commit()
    finally:
        conexion.close()

    return codigo


def validar_codigo(id_cliente, codigo):
    """
    Valida el último código del cliente contra reglas de vigencia, uso e intentos.
    Retorna: 'correcto', 'incorrecto', 'expirado_o_usado' o 'intentos_agotados'.
    """
    codigo_limpio = (codigo or '').strip()
    ahora_utc = datetime.now(timezone.utc)

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT id, codigo_hash, fecha_expiracion, intentos_fallidos, usado, verificado
            FROM codigos_recuperacion
            WHERE id_cliente = ?
            ORDER BY id DESC
            LIMIT 1
            ''',
            (id_cliente,)
        )
        registro = cursor.fetchone()

        if not registro or registro['usado'] == 1 or registro['verificado'] == 1:
            return 'expirado_o_usado'

        if registro['intentos_fallidos'] >= MAX_INTENTOS_FALLIDOS:
            cursor.execute(
                'UPDATE codigos_recuperacion SET usado = 1 WHERE id = ?',
                (registro['id'],)
            )
            conexion.commit()
            return 'intentos_agotados'

        fecha_expiracion = datetime.fromisoformat(registro['fecha_expiracion'])
        if fecha_expiracion.tzinfo is None:
            fecha_expiracion = fecha_expiracion.replace(tzinfo=timezone.utc)

        if ahora_utc > fecha_expiracion:
            cursor.execute(
                'UPDATE codigos_recuperacion SET usado = 1 WHERE id = ?',
                (registro['id'],)
            )
            conexion.commit()
            return 'expirado_o_usado'

        hash_calculado = hashear_codigo(id_cliente, codigo_limpio)
        if hmac.compare_digest(registro['codigo_hash'], hash_calculado):
            cursor.execute(
                '''
                UPDATE codigos_recuperacion
                SET verificado = 1, usado = 1, fecha_verificacion = ?
                WHERE id = ?
                ''',
                (ahora_utc.isoformat(), registro['id'])
            )
            conexion.commit()
            return 'correcto'

        nuevos_intentos = registro['intentos_fallidos'] + 1
        if nuevos_intentos >= MAX_INTENTOS_FALLIDOS:
            cursor.execute(
                'UPDATE codigos_recuperacion SET intentos_fallidos = ?, usado = 1 WHERE id = ?',
                (nuevos_intentos, registro['id'])
            )
            conexion.commit()
            return 'intentos_agotados'

        cursor.execute(
            'UPDATE codigos_recuperacion SET intentos_fallidos = ? WHERE id = ?',
            (nuevos_intentos, registro['id'])
        )
        conexion.commit()
        return 'incorrecto'
    finally:
        conexion.close()


def segundos_para_reenviar(id_cliente):
    """Retorna cuántos segundos faltan para cumplir la espera mínima de 60 segundos."""
    ahora_utc = datetime.now(timezone.utc)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT fecha_creacion
            FROM codigos_recuperacion
            WHERE id_cliente = ?
            ORDER BY id DESC
            LIMIT 1
            ''',
            (id_cliente,)
        )
        registro = cursor.fetchone()
    finally:
        conexion.close()

    if not registro:
        return 0

    fecha_creacion = datetime.fromisoformat(registro['fecha_creacion'])
    if fecha_creacion.tzinfo is None:
        fecha_creacion = fecha_creacion.replace(tzinfo=timezone.utc)

    transcurrido = (ahora_utc - fecha_creacion).total_seconds()
    restante = ESPERA_REENVIO_SEGUNDOS - transcurrido
    if restante <= 0:
        return 0
    return math.ceil(restante)


def enviar_codigo_recuperacion(correo, codigo):
    """
    Envía por correo real (SMTP con STARTTLS) el código de verificación en texto plano.
    Retorna True si el envío fue exitoso, False si faltó configuración o ocurrió un fallo.
    Nunca expone el código ni las credenciales en logs o excepciones.
    """
    _cargar_entorno()

    servidor = os.environ.get('MAIL_SERVER', '').strip()
    puerto_texto = os.environ.get('MAIL_PORT', '587').strip()
    usuario = os.environ.get('MAIL_USERNAME', '').strip()
    contrasena = os.environ.get('MAIL_PASSWORD', '')
    usar_tls = os.environ.get('MAIL_USE_TLS', 'true').strip().lower() in ('1', 'true', 'si', 'yes', 'on')
    remitente = os.environ.get('MAIL_FROM', '').strip() or usuario

    if not servidor or not usuario or not contrasena or not remitente:
        logger.error("No se pudo enviar correo de recuperación: configuración SMTP incompleta.")
        return False

    try:
        puerto = int(puerto_texto)
    except ValueError:
        logger.error("No se pudo enviar correo de recuperación: puerto SMTP inválido.")
        return False

    mensaje = EmailMessage()
    mensaje['Subject'] = "Código de verificación – Legalis"
    mensaje['From'] = remitente
    mensaje['To'] = correo
    mensaje.set_content(
        f"Hola. Recibimos una solicitud para restablecer la contraseña de tu cuenta en Legalis. "
        f"Tu código de verificación es: {codigo}. "
        f"Este código vence en 10 minutos y solo puede usarse una vez. "
        f"Si no solicitaste este cambio, ignora este mensaje: tu contraseña no será modificada."
    )

    try:
        with smtplib.SMTP(servidor, puerto, timeout=TIEMPO_ESPERA_SMTP_SEGUNDOS) as smtp:
            smtp.ehlo()
            if usar_tls:
                smtp.starttls()
                smtp.ehlo()
            smtp.login(usuario, contrasena)
            smtp.send_message(mensaje)
        return True
    except (smtplib.SMTPException, OSError, sqlite3.Error) as error:
        codigo_smtp = getattr(error, 'smtp_code', '')
        logger.error(
            "Fallo al enviar correo de recuperación (%s %s).",
            type(error).__name__,
            codigo_smtp,
        )
        return False


def buscar_usuario_activo_por_correo(correo):
    """
    Busca un usuario por correo electrónico (sin distinguir mayúsculas/minúsculas)
    y verifica que su cuenta se encuentre en estado 'ACTIVO'.
    Retorna el diccionario con id, correo_electronico y estado, o None si no aplica.
    """
    correo_limpio = (correo or '').strip()
    if not correo_limpio:
        return None

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT id, correo_electronico, estado
            FROM usuarios
            WHERE UPPER(correo_electronico) = UPPER(?)
            LIMIT 1
            ''',
            (correo_limpio,)
        )
        fila = cursor.fetchone()
    finally:
        conexion.close()

    if not fila or fila['estado'] != 'ACTIVO':
        return None

    return {
        'id': fila['id'],
        'correo_electronico': fila['correo_electronico'],
        'estado': fila['estado'],
    }


def obtener_ultimo_codigo_verificado_id(id_cliente):
    """Retorna el id del último registro verificado de codigos_recuperacion para el cliente."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT id
            FROM codigos_recuperacion
            WHERE id_cliente = ? AND verificado = 1
            ORDER BY id DESC
            LIMIT 1
            ''',
            (id_cliente,)
        )
        fila = cursor.fetchone()
    finally:
        conexion.close()

    return fila['id'] if fila else None


def _asegurar_columna_consumido(conexion):
    """Agrega la columna consumido a codigos_recuperacion si la BD fue creada antes."""
    cursor = conexion.cursor()
    columnas = [r['name'] for r in cursor.execute('PRAGMA table_info(codigos_recuperacion)').fetchall()]
    if 'consumido' not in columnas:
        cursor.execute(
            'ALTER TABLE codigos_recuperacion ADD COLUMN consumido INTEGER NOT NULL DEFAULT 0'
        )
        conexion.commit()


def verificar_registro_para_cambio(id_registro, id_cliente):
    """
    Comprueba que el registro verificado exista, pertenezca al cliente, tenga
    verificado = 1, consumido = 0 y su fecha_verificacion tenga menos de 15 minutos (UTC).
    """
    if not id_registro or not id_cliente:
        return False

    ahora_utc = datetime.now(timezone.utc)
    conexion = obtener_conexion()
    try:
        _asegurar_columna_consumido(conexion)
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT id, id_cliente, verificado, consumido, fecha_verificacion
            FROM codigos_recuperacion
            WHERE id = ? AND id_cliente = ?
            LIMIT 1
            ''',
            (id_registro, id_cliente)
        )
        fila = cursor.fetchone()
    finally:
        conexion.close()

    if not fila or fila['verificado'] != 1 or fila['consumido'] != 0:
        return False

    if not fila['fecha_verificacion']:
        return False

    fecha_ver = datetime.fromisoformat(fila['fecha_verificacion'])
    if fecha_ver.tzinfo is None:
        fecha_ver = fecha_ver.replace(tzinfo=timezone.utc)

    return (ahora_utc - fecha_ver) < timedelta(minutes=VIGENCIA_VERIFICACION_MINUTOS)


def actualizar_contrasena_y_consumir(id_cliente, id_registro, nueva_contrasena):
    """
    Cifra la nueva contraseña con generate_password_hash (mismo mecanismo del sistema),
    actualiza solo la contraseña de ese cliente e invalida todos sus códigos.
    Retorna True si el registro verificado seguía vigente y se actualizó correctamente.
    """
    ahora_utc = datetime.now(timezone.utc)
    hash_nuevo = generate_password_hash(nueva_contrasena)

    conexion = obtener_conexion()
    try:
        _asegurar_columna_consumido(conexion)
        cursor = conexion.cursor()
        cursor.execute(
            '''
            SELECT id, verificado, consumido, fecha_verificacion
            FROM codigos_recuperacion
            WHERE id = ? AND id_cliente = ?
            LIMIT 1
            ''',
            (id_registro, id_cliente)
        )
        fila = cursor.fetchone()
        if not fila or fila['verificado'] != 1 or fila['consumido'] != 0 or not fila['fecha_verificacion']:
            return False

        fecha_ver = datetime.fromisoformat(fila['fecha_verificacion'])
        if fecha_ver.tzinfo is None:
            fecha_ver = fecha_ver.replace(tzinfo=timezone.utc)

        if (ahora_utc - fecha_ver) >= timedelta(minutes=VIGENCIA_VERIFICACION_MINUTOS):
            return False

        cursor.execute(
            'UPDATE usuarios SET contrasena_hash = ? WHERE id = ?',
            (hash_nuevo, id_cliente)
        )
        cursor.execute(
            'UPDATE codigos_recuperacion SET usado = 1, consumido = 1 WHERE id_cliente = ?',
            (id_cliente,)
        )
        conexion.commit()
        return True
    finally:
        conexion.close()
