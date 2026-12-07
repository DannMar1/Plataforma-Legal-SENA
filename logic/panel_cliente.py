# ═══════════════════════════════════════════════════════════
# ARCHIVO:    panel_cliente.py
# FUNCIÓN:    Modelo del módulo "Panel de Compra del Cliente" (Mis compras)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

import sqlite3

from database.conexion import obtener_conexion


def verificar_cliente_activo(cliente_id):
    """Verifica en SQLite3 que el usuario exista con rol 'CLIENTE' y estado 'ACTIVO'."""  # RN02
    conexion = None
    try:
        conexion = obtener_conexion()
        fila = conexion.execute(
            "SELECT rol, estado FROM usuarios WHERE id = ? LIMIT 1",
            (cliente_id,),
        ).fetchone()
        if fila is None:
            return False, None
        return (fila['rol'] == 'CLIENTE' and fila['estado'] == 'ACTIVO'), fila['rol']
    except sqlite3.Error:
        return False, None
    finally:
        if conexion:
            conexion.close()


def listar_historial_cliente(cliente_id, filtro='todas'):
    """Consulta compras JOIN plantillas y valoraciones filtradas por id_cliente."""  # RN04, RN05, RN10, RN11
    conexion = None
    try:
        conexion = obtener_conexion()
        condicion_estado = ""
        parametros = [cliente_id]
        if filtro == 'aprobadas':
            condicion_estado = " AND c.estado = ?"
            parametros.append('Completada')
        elif filtro == 'no_aprobadas':
            condicion_estado = " AND c.estado != ?"
            parametros.append('Completada')

        filas = conexion.execute(
            f"""
            SELECT c.id, c.cliente_id, c.plantilla_id, c.precio, c.fecha_hora, c.estado,
                   p.nombre AS plantilla_nombre, p.categoria AS plantilla_categoria,
                   v.puntaje AS valoracion,
                   EXISTS (
                       SELECT 1 FROM compras c2
                       WHERE c2.cliente_id = c.cliente_id
                         AND c2.plantilla_id = c.plantilla_id
                         AND c2.estado = 'Completada'
                   ) AS ya_comprada
            FROM compras c
            JOIN plantillas p ON p.id = c.plantilla_id
            LEFT JOIN valoraciones v ON v.cliente_id = c.cliente_id AND v.plantilla_id = c.plantilla_id
            WHERE c.cliente_id = ?{condicion_estado}
            ORDER BY c.fecha_hora DESC, c.id DESC
            """,
            tuple(parametros),
        ).fetchall()

        resultado = []
        for fila in filas:
            item = dict(fila)
            item['estado_oficial'] = 'APROBADA' if item['estado'] == 'Completada' else 'NO_APROBADA'
            item['puede_reintentar'] = (item['estado_oficial'] != 'APROBADA') and (not bool(item.get('ya_comprada')))
            resultado.append(item)
        return True, resultado
    except sqlite3.Error:
        return False, 'ERROR_BD'
    finally:
        if conexion:
            conexion.close()


def obtener_compra_para_descarga(id_compra, cliente_id):
    """Obtiene los datos de descarga de una compra validando propiedad y estado aprobado sin exigir plantilla ACTIVO."""  # RN06, RN07, RN09
    conexion = None
    try:
        conexion = obtener_conexion()
        fila = conexion.execute(
            """
            SELECT c.id, c.cliente_id, c.estado, p.nombre AS plantilla_nombre, p.archivo_word
            FROM compras c
            JOIN plantillas p ON p.id = c.plantilla_id
            WHERE c.id = ?
            LIMIT 1
            """,
            (id_compra,),
        ).fetchone()
        if fila is None:
            return 'NO_EXISTE', None
        if fila['cliente_id'] != cliente_id:
            return 'NO_AUTORIZADO', None
        if fila['estado'] != 'Completada':
            return 'NO_APROBADA', None
        return 'OK', dict(fila)
    except sqlite3.Error:
        return 'ERROR_BD', None
    finally:
        if conexion:
            conexion.close()


def guardar_valoracion(cliente_id, plantilla_id, puntaje):
    """Guarda o actualiza la valoración (1..5) si el cliente tiene compra aprobada."""  # RN10
    if isinstance(puntaje, bool):
        return False, 'INVALIDO'
    try:
        puntaje_int = int(puntaje)
    except (TypeError, ValueError):
        return False, 'INVALIDO'
    if puntaje_int < 1 or puntaje_int > 5:
        return False, 'INVALIDO'

    conexion = None
    try:
        conexion = obtener_conexion()
        aprobada = conexion.execute(
            """
            SELECT 1 FROM compras
            WHERE cliente_id = ? AND plantilla_id = ? AND estado = ?
            LIMIT 1
            """,
            (cliente_id, plantilla_id, 'Completada'),
        ).fetchone()
        if aprobada is None:
            return False, 'NO_AUTORIZADO'

        conexion.execute(
            """
            INSERT INTO valoraciones (cliente_id, plantilla_id, puntaje, fecha_actualizacion)
            VALUES (?, ?, ?, datetime('now'))
            ON CONFLICT(cliente_id, plantilla_id)
            DO UPDATE SET puntaje = excluded.puntaje, fecha_actualizacion = datetime('now')
            """,
            (cliente_id, plantilla_id, puntaje_int),
        )
        conexion.commit()
        return True, None
    except sqlite3.Error:
        if conexion:
            conexion.rollback()
        return False, 'ERROR_BD'
    finally:
        if conexion:
            conexion.close()
