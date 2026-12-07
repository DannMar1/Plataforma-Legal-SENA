# ═══════════════════════════════════════════════════════════
# ARCHIVO:    compra.py
# FUNCIÓN:    Capa Modelo del módulo "Compras"
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

from datetime import datetime, timezone
import sqlite3

from database.conexion import obtener_conexion

ESTADOS_COMPRA_VALIDOS = ('Completada', 'Fallida', 'ERROR_SERVIDOR')


def plantilla_comprada_por(cliente_id, plantilla_id):
    """Retorna True solo si existe una compra 'Completada' de esa plantilla para el cliente."""
    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            """
            SELECT 1
            FROM compras
            WHERE cliente_id = ? AND plantilla_id = ? AND estado = ?
            LIMIT 1
            """,
            (cliente_id, plantilla_id, 'Completada'),
        ).fetchone()
        return fila is not None
    finally:
        conexion.close()


def registrar_compra(cliente_id, plantilla_id, estado):
    """
    Registra una compra ('Completada' o 'Fallida') copiando el precio vigente
    de la plantilla y la fecha/hora UTC actual dentro de una transacción.
    Retorna el id de la compra creada, o None si la plantilla no existe,
    el estado es inválido o el cliente ya completó la compra de esa plantilla.
    """
    if estado not in ESTADOS_COMPRA_VALIDOS:
        return None

    ahora_utc = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()

        if estado == 'Completada':
            ya_comprada = cursor.execute(
                """
                SELECT 1
                FROM compras
                WHERE cliente_id = ? AND plantilla_id = ? AND estado = ?
                LIMIT 1
                """,
                (cliente_id, plantilla_id, 'Completada'),
            ).fetchone()
            if ya_comprada is not None:
                conexion.rollback()
                return None

        plantilla = cursor.execute(
            "SELECT precio FROM plantillas WHERE id = ? LIMIT 1",
            (plantilla_id,),
        ).fetchone()
        if plantilla is None:
            conexion.rollback()
            return None

        cursor.execute(
            """
            INSERT INTO compras (cliente_id, plantilla_id, precio, fecha_hora, estado)
            VALUES (?, ?, ?, ?, ?)
            """,
            (cliente_id, plantilla_id, int(plantilla['precio']), ahora_utc, estado),
        )
        compra_id = cursor.lastrowid
        conexion.commit()
        return compra_id
    except sqlite3.Error:
        conexion.rollback()
        return None
    finally:
        conexion.close()


def listar_compras_cliente(cliente_id):
    """Lista las compras ('Completada' y 'Fallida') del cliente ordenadas de la más reciente a la más antigua."""
    conexion = obtener_conexion()
    try:
        filas = conexion.execute(
            """
            SELECT c.id, c.cliente_id, c.plantilla_id, c.precio, c.fecha_hora, c.estado,
                   p.nombre AS plantilla_nombre, p.categoria AS plantilla_categoria, p.portada AS plantilla_portada
            FROM compras c
            JOIN plantillas p ON p.id = c.plantilla_id
            WHERE c.cliente_id = ? AND c.estado IN (?, ?)
            ORDER BY c.fecha_hora DESC, c.id DESC
            """,
            (cliente_id, 'Completada', 'Fallida'),
        ).fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()


def plantilla_tiene_compras(plantilla_id):
    """Retorna True si la plantilla tiene al menos una compra en estado 'Completada'."""
    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            """
            SELECT 1
            FROM compras
            WHERE plantilla_id = ? AND estado = ?
            LIMIT 1
            """,
            (plantilla_id, 'Completada'),
        ).fetchone()
        return fila is not None
    finally:
        conexion.close()
