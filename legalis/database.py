import os
import sqlite3
from flask import current_app, g


def get_db():
    """Obtiene la conexión SQLite asociada al contexto actual de la petición."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(exception=None):
    """Cierra la conexión SQLite al finalizar el contexto de la petición."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Crea las tablas definidas en schema.sql y carga seed.sql solo si la BD está vacía."""
    db = get_db()
    raiz = current_app.root_path

    ruta_schema = os.path.join(raiz, "schema.sql")
    with open(ruta_schema, "r", encoding="utf-8") as archivo_schema:
        db.executescript(archivo_schema.read())

    total_plantillas = db.execute("SELECT COUNT(*) AS total FROM plantillas").fetchone()["total"]
    total_usuarios = db.execute("SELECT COUNT(*) AS total FROM usuarios").fetchone()["total"]

    if total_plantillas == 0 and total_usuarios == 0:
        ruta_seed = os.path.join(raiz, "seed.sql")
        with open(ruta_seed, "r", encoding="utf-8") as archivo_seed:
            db.executescript(archivo_seed.read())
        db.commit()


def obtener_plantillas_activas():
    """Consulta las plantillas con estado 'activa' ordenadas por identificador."""
    db = get_db()
    cursor = db.execute(
        """
        SELECT id, nombre, descripcion, categoria, precio, imagen, estado, fecha_creacion
        FROM plantillas
        WHERE estado = ?
        ORDER BY id ASC
        """,
        ("activa",),
    )
    return cursor.fetchall()


def init_app(app):
    """Registra el cierre de conexión e inicializa el esquema y datos semilla al arrancar."""
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()
