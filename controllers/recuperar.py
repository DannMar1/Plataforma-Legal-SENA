# ═══════════════════════════════════════════════════════════
# ARCHIVO:    recuperar.py
# FUNCIÓN:    Controlador del módulo "Recuperar contraseña"
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

from datetime import datetime, timezone
import math
import re
import time

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from logic.recuperacion import (
    ESPERA_REENVIO_SEGUNDOS,
    MAX_INTENTOS_FALLIDOS,
    actualizar_contrasena_y_consumir,
    buscar_usuario_activo_por_correo,
    crear_codigo,
    enviar_codigo_recuperacion,
    hashear_codigo,
    obtener_ultimo_codigo_verificado_id,
    segundos_para_reenviar,
    validar_codigo,
    verificar_registro_para_cambio,
)

recuperar_bp = Blueprint('recuperar', __name__, url_prefix='/recuperar')

PATRON_CORREO = re.compile(
    r'^[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
)
PATRON_CODIGO = re.compile(r'^\d{6}$')

MSJ_SOLICITUD_ENVIADA = (
    "Si el correo está registrado, recibirás un código de verificación en los próximos minutos."
)
MSJ_REENVIO_ENVIADO = (
    "Si el correo está registrado, recibirás un nuevo código de verificación."
)


def _segundos_espera_sesion():
    """Calcula los segundos de espera restantes a partir de la marca en sesión."""
    marca = session.get('rc_ultimo_envio')
    if not marca:
        return 0
    try:
        ultimo = datetime.fromisoformat(marca)
    except ValueError:
        return 0
    if ultimo.tzinfo is None:
        ultimo = ultimo.replace(tzinfo=timezone.utc)
    transcurrido = (datetime.now(timezone.utc) - ultimo).total_seconds()
    restante = ESPERA_REENVIO_SEGUNDOS - transcurrido
    return math.ceil(restante) if restante > 0 else 0


def _calcular_espera_restante(correo):
    """Obtiene la espera restante de forma uniforme exista o no el correo."""
    espera_sesion = _segundos_espera_sesion()
    usuario = buscar_usuario_activo_por_correo(correo)
    if usuario:
        return max(espera_sesion, segundos_para_reenviar(usuario['id']))
    return espera_sesion


def _procesar_envio_codigo(correo_normalizado):
    """
    Ejecuta la creación y envío del código solo si el usuario existe y está activo.
    Mantiene un comportamiento uniforme sin revelar la existencia de la cuenta.
    """
    inicio = time.monotonic()
    usuario = buscar_usuario_activo_por_correo(correo_normalizado)
    if usuario:
        codigo = crear_codigo(usuario['id'])
        enviar_codigo_recuperacion(correo_normalizado, codigo)
    else:
        # Operación equivalente sin envío real para evitar diferencias triviales
        hashear_codigo(0, '000000')

    transcurrido = time.monotonic() - inicio
    if transcurrido < 0.15:
        time.sleep(0.15 - transcurrido)


def solicitar_recuperacion():
    """Pantalla 1 (/recuperar): ingreso y validación del correo electrónico."""
    if request.method == 'GET':
        return render_template('recuperar_contrasena.html', correo_ingresado='', error_correo='')

    correo_ingresado = request.form.get('correo_electronico', '').strip()

    if not correo_ingresado:
        return render_template(
            'recuperar_contrasena.html',
            correo_ingresado=correo_ingresado,
            error_correo='Este campo es obligatorio',
        )

    if not PATRON_CORREO.fullmatch(correo_ingresado):
        return render_template(
            'recuperar_contrasena.html',
            correo_ingresado=correo_ingresado,
            error_correo='Correo electrónico inválido. Verifique e intente nuevamente',
        )

    correo_normalizado = correo_ingresado.lower()
    session['rc_correo'] = correo_normalizado
    session['rc_ultimo_envio'] = datetime.now(timezone.utc).isoformat()
    session['rc_intentos_ficticios'] = 0
    session.pop('rc_id_verificado', None)

    _procesar_envio_codigo(correo_normalizado)

    flash(MSJ_SOLICITUD_ENVIADA, 'exito')
    return redirect(url_for('recuperar.verificar'))


@recuperar_bp.route('/verificar', methods=['GET', 'POST'])
def verificar():
    """Pantalla 2 (/recuperar/verificar): verificación del código de 6 dígitos."""
    correo = session.get('rc_correo')
    if not correo:
        return redirect(url_for('recuperar'))

    if request.method == 'GET':
        return render_template(
            'recuperar_verificacion.html',
            error_codigo='',
            segundos_espera=_calcular_espera_restante(correo),
        )

    codigo_ingresado = request.form.get('codigo', '').strip()

    if not codigo_ingresado:
        return render_template(
            'recuperar_verificacion.html',
            error_codigo='Este campo es obligatorio',
            segundos_espera=_calcular_espera_restante(correo),
        )

    if not PATRON_CODIGO.fullmatch(codigo_ingresado):
        return render_template(
            'recuperar_verificacion.html',
            error_codigo='El código debe tener 6 dígitos numéricos',
            segundos_espera=_calcular_espera_restante(correo),
        )

    usuario = buscar_usuario_activo_por_correo(correo)
    if usuario:
        resultado = validar_codigo(usuario['id'], codigo_ingresado)
        if resultado == 'correcto':
            id_verificado = obtener_ultimo_codigo_verificado_id(usuario['id'])
            session['rc_id_verificado'] = id_verificado
            return redirect('/recuperar/nueva')

        if resultado == 'intentos_agotados':
            mensaje_error = 'Has superado el número máximo de intentos. Solicita un nuevo código.'
        else:
            mensaje_error = 'El código ingresado es incorrecto o ha expirado.'

        return render_template(
            'recuperar_verificacion.html',
            error_codigo=mensaje_error,
            segundos_espera=_calcular_espera_restante(correo),
        )

    # Flujo equivalente controlado por sesión cuando el correo no existe o no está activo
    intentos = session.get('rc_intentos_ficticios', 0) + 1
    session['rc_intentos_ficticios'] = intentos
    if intentos >= MAX_INTENTOS_FALLIDOS:
        mensaje_error = 'Has superado el número máximo de intentos. Solicita un nuevo código.'
    else:
        mensaje_error = 'El código ingresado es incorrecto o ha expirado.'

    return render_template(
        'recuperar_verificacion.html',
        error_codigo=mensaje_error,
        segundos_espera=_calcular_espera_restante(correo),
    )


@recuperar_bp.route('/reenviar', methods=['POST'])
def reenviar():
    """Reenvía un nuevo código respetando la espera mínima de 60 segundos."""
    correo = session.get('rc_correo')
    if not correo:
        return redirect(url_for('recuperar'))

    espera = _calcular_espera_restante(correo)
    if espera > 0:
        flash(f'Debes esperar {espera} segundos para solicitar un nuevo código.', 'excepcion')
        return redirect(url_for('recuperar.verificar'))

    session['rc_ultimo_envio'] = datetime.now(timezone.utc).isoformat()
    session['rc_intentos_ficticios'] = 0
    _procesar_envio_codigo(correo)

    flash(MSJ_REENVIO_ENVIADO, 'exito')
    return redirect(url_for('recuperar.verificar'))


def _limpiar_sesion_recuperacion():
    """Elimina de la sesión los datos temporales del proceso de recuperación."""
    session.pop('rc_correo', None)
    session.pop('rc_ultimo_envio', None)
    session.pop('rc_intentos_ficticios', None)
    session.pop('rc_id_verificado', None)


@recuperar_bp.route('/nueva', methods=['GET', 'POST'])
def nueva():
    """Pantalla 3 (/recuperar/nueva): definición de nueva contraseña tras verificación."""
    correo = session.get('rc_correo')
    id_verificado = session.get('rc_id_verificado')
    usuario = buscar_usuario_activo_por_correo(correo) if correo else None

    if not usuario or not verificar_registro_para_cambio(id_verificado, usuario['id']):
        _limpiar_sesion_recuperacion()
        return redirect(url_for('recuperar'))

    if request.method == 'GET':
        return render_template('recuperar_nueva.html', errores={})

    contrasena = request.form.get('contrasena', '')
    confirmar = request.form.get('confirmar_contrasena', '')
    errores = {}

    # 1. Campos vacíos
    if len(contrasena.strip()) == 0:
        errores['contrasena'] = 'Este campo es obligatorio'
    if len(confirmar.strip()) == 0:
        errores['confirmar_contrasena'] = 'Este campo es obligatorio'
    if errores:
        return render_template('recuperar_nueva.html', errores=errores)

    # 2. Coincidencia
    if contrasena != confirmar:
        errores['confirmar_contrasena'] = 'Las contraseñas no coinciden. Verifique e intente nuevamente'
        return render_template('recuperar_nueva.html', errores=errores)

    # 3. Reglas del registro (Opción B: mínimo 8 caracteres)
    if len(contrasena) < 8:
        errores['contrasena'] = 'La contraseña debe tener al menos 8 caracteres'
        return render_template('recuperar_nueva.html', errores=errores)

    actualizado = actualizar_contrasena_y_consumir(usuario['id'], id_verificado, contrasena)
    _limpiar_sesion_recuperacion()
    if not actualizado:
        return redirect(url_for('recuperar'))

    session['rc_completado'] = True
    return redirect(url_for('recuperar.listo'))


@recuperar_bp.route('/listo', methods=['GET'])
def listo():
    """Pantalla 4 (/recuperar/listo): confirmación final sin botones ni enlaces."""
    if not session.pop('rc_completado', False):
        return redirect(url_for('recuperar'))

    return render_template('recuperar_listo.html')
