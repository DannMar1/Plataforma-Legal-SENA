import sqlite3

from database.conexion import obtener_conexion

ESTADOS_FILTRO_VALIDOS = ('Todos', 'APROBADA', 'NO_APROBADA', 'ERROR_SERVIDOR')


def _mapear_estado_oficial(estado_bd):
    if estado_bd == 'Completada':
        return 'APROBADA', 'APROBADA'
    if estado_bd == 'ERROR_SERVIDOR':
        return 'ERROR_SERVIDOR', 'ERROR DE SERVIDOR'
    return 'NO_APROBADA', 'NO APROBADA'


def obtener_resumen_ventas():
    conexion = None
    try:
        conexion = obtener_conexion()
        fila = conexion.execute(
            """
            SELECT
                COALESCE(SUM(CASE WHEN estado = 'Completada' THEN precio ELSE 0 END), 0) AS total_recaudado,
                COALESCE(SUM(CASE WHEN estado = 'Completada' THEN 1 ELSE 0 END), 0) AS aprobadas,
                COALESCE(SUM(CASE WHEN estado != 'Completada' THEN 1 ELSE 0 END), 0) AS no_aprobadas,
                COUNT(*) AS total_registros
            FROM compras
            """
        ).fetchone()
        return True, {
            'total_recaudado': int(fila['total_recaudado']),
            'aprobadas': int(fila['aprobadas']),
            'no_aprobadas': int(fila['no_aprobadas']),
            'total_registros': int(fila['total_registros']),
        }
    except sqlite3.Error:
        return False, None
    finally:
        if conexion:
            conexion.close()


def listar_compras_admin(q='', estado='Todos'):
    termino = (q or '').strip()
    estado_norm = estado if estado in ESTADOS_FILTRO_VALIDOS else 'Todos'

    conexion = None
    try:
        conexion = obtener_conexion()
        condiciones = []
        parametros = []

        if termino:
            escapado = termino.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
            patron = f"%{escapado}%"
            condiciones.append(
                "(u.nombre_completo LIKE ? ESCAPE '\\' "
                "OR u.correo_electronico LIKE ? ESCAPE '\\' "
                "OR p.nombre LIKE ? ESCAPE '\\')"
            )
            parametros.extend([patron, patron, patron])

        if estado_norm == 'APROBADA':
            condiciones.append("c.estado = ?")
            parametros.append('Completada')
        elif estado_norm == 'NO_APROBADA':
            condiciones.append("c.estado = ?")
            parametros.append('Fallida')
        elif estado_norm == 'ERROR_SERVIDOR':
            condiciones.append("c.estado = ?")
            parametros.append('ERROR_SERVIDOR')

        sql = """
            SELECT c.id, c.fecha_hora, c.precio, c.estado,
                   u.nombre_completo AS cliente_nombre, u.correo_electronico AS cliente_correo,
                   p.nombre AS plantilla_nombre
            FROM compras c
            JOIN usuarios u ON u.id = c.cliente_id
            JOIN plantillas p ON p.id = c.plantilla_id
        """
        if condiciones:
            sql += " WHERE " + " AND ".join(condiciones)
        sql += " ORDER BY c.fecha_hora DESC, c.id DESC"

        filas = conexion.execute(sql, tuple(parametros)).fetchall()
        resultado = []
        for fila in filas:
            codigo_estado, texto_estado = _mapear_estado_oficial(fila['estado'])
            resultado.append({
                'id': fila['id'],
                'fecha_hora': fila['fecha_hora'],
                'precio': int(fila['precio']),
                'estado_codigo': codigo_estado,
                'estado_texto': texto_estado,
                'cliente_nombre': fila['cliente_nombre'],
                'cliente_correo': fila['cliente_correo'],
                'plantilla_nombre': fila['plantilla_nombre'],
            })
        return True, resultado
    except sqlite3.Error:
        return False, None
    finally:
        if conexion:
            conexion.close()
