# ═══════════════════════════════════════════════════════════
# ARCHIVO:    compras.py
# FUNCIÓN:    Controlador del módulo "Compras"
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

import hmac
import logging
import os
import secrets

from flask import (  # type: ignore
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)

from database.conexion import obtener_conexion
from database.config import RUTA_PORTADAS, RUTA_WORD_PRIVADA
from logic.compra import (
    listar_compras_cliente,
    plantilla_comprada_por,
    registrar_compra,
)
from logic.plantilla import Plantilla

logger = logging.getLogger(__name__)

compras_bp = Blueprint('compras', __name__)

IMAGEN_INSTITUCIONAL = 'img/logo/logo.svg'


def _obtener_csrf_token():
    """Obtiene o genera el token CSRF almacenado en la sesión."""
    token = session.get('csrf_token')
    if not token:
        token = secrets.token_urlsafe(32)
        session['csrf_token'] = token
    return token


def _validar_csrf():
    """Valida el token CSRF enviado en el formulario contra el de la sesión."""
    token_sesion = session.get('csrf_token', '')
    token_form = request.form.get('csrf_token', '')
    return bool(token_sesion and token_form and hmac.compare_digest(token_sesion, token_form))


def _portada_en_disco(nombre_portada):
    nombre_limpio = os.path.basename(str(nombre_portada or '').strip())
    if not nombre_limpio:
        return False
    return os.path.isfile(os.path.join(RUTA_PORTADAS, nombre_limpio))


def _validar_acceso_compra(plantilla_id):
    """
    Valida sesión, rol, disponibilidad de la plantilla y compra previa.
    Retorna (plantilla, respuesta_redireccion). Si respuesta_redireccion no es None,
    el controlador debe retornarla de inmediato.
    """
    if not session.get('cliente_id'):
        return None, redirect(url_for('ingreso', next=url_for('compras.checkout', plantilla_id=plantilla_id)))

    if session.get('rol') == 'ADMINISTRADOR':
        flash('Los usuarios administradores no realizan compras desde esta vista.', 'excepcion')
        return None, redirect(url_for('detalle_plantilla.ver_detalle', id=plantilla_id))

    ok, resultado = Plantilla.obtener_detalle_activo(plantilla_id)
    if not ok or not resultado:
        flash('La plantilla solicitada no está disponible.', 'excepcion')
        return None, redirect(url_for('inicio'))

    if plantilla_comprada_por(session['cliente_id'], plantilla_id):
        return None, redirect(url_for('compras.descargar', plantilla_id=plantilla_id))

    return resultado, None


@compras_bp.route('/comprar/<int:plantilla_id>', methods=['GET'])
def checkout(plantilla_id):
    """Muestra la pantalla de checkout para una plantilla activa y no comprada aún."""
    plantilla, redir = _validar_acceso_compra(plantilla_id)
    if redir is not None:
        return redir

    return render_template(
        'compra_checkout.html',
        plantilla=plantilla,
        portada_existe=_portada_en_disco(plantilla.get('portada')),
        imagen_institucional=IMAGEN_INSTITUCIONAL,
        csrf_token=_obtener_csrf_token(),
    )


@compras_bp.route('/comprar/<int:plantilla_id>/pago', methods=['POST'])
def procesar_pago(plantilla_id):
    """Procesa la simulación de pago (200, 402 o 500) con validación CSRF y de servidor."""
    if not _validar_csrf():
        abort(400)

    plantilla, redir = _validar_acceso_compra(plantilla_id)
    if redir is not None:
        return redir

    cliente_id = session['cliente_id']
    escenario = request.form.get('escenario', '').strip()

    if escenario == '200':
        compra_id = registrar_compra(cliente_id, plantilla_id, 'Completada')
        if compra_id is None:
            logger.error("Error de BD al registrar compra Completada (cliente=%s, plantilla=%s)", cliente_id, plantilla_id)
            return render_template('compra_resultado.html', estado_resultado='error', plantilla_id=plantilla_id), 500
        return render_template(
            'compra_resultado.html',
            estado_resultado='aprobado',
            plantilla=plantilla,
            plantilla_id=plantilla_id,
            compra_id=compra_id,
        )

    if escenario == '402':
        compra_id = registrar_compra(cliente_id, plantilla_id, 'Fallida')
        if compra_id is None:
            logger.error("Error de BD al registrar compra Fallida (cliente=%s, plantilla=%s)", cliente_id, plantilla_id)
            return render_template('compra_resultado.html', estado_resultado='error', plantilla_id=plantilla_id), 500
        return render_template(
            'compra_resultado.html',
            estado_resultado='rechazado',
            plantilla=plantilla,
            plantilla_id=plantilla_id,
        )

    return render_template(
        'compra_resultado.html',
        estado_resultado='error',
        plantilla_id=plantilla_id,
    ), 500


@compras_bp.route('/descargar/<int:plantilla_id>', methods=['GET'])
def descargar(plantilla_id):
    """Descarga el documento Word solo si el cliente tiene compra 'Completada'."""
    if not session.get('cliente_id'):
        return redirect(url_for('ingreso', next=url_for('compras.descargar', plantilla_id=plantilla_id)))

    if not plantilla_comprada_por(session['cliente_id'], plantilla_id):
        abort(403)

    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            "SELECT nombre, archivo_word FROM plantillas WHERE id = ? LIMIT 1",
            (plantilla_id,),
        ).fetchone()
    finally:
        conexion.close()

    if not fila or not fila['archivo_word']:
        flash('Documento no disponible, intenta nuevamente', 'excepcion')
        return redirect(url_for('compras.mis_compras'))

    nombre_archivo = os.path.basename(str(fila['archivo_word']).strip())
    ruta_word = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
    if not os.path.isfile(ruta_word):
        flash('Documento no disponible, intenta nuevamente', 'excepcion')
        return redirect(url_for('compras.mis_compras'))

    return send_file(
        ruta_word,
        as_attachment=True,
        download_name=f"{fila['nombre']}.docx",
    )


@compras_bp.route('/mis-compras', methods=['GET'])
def mis_compras():
    """Lista las compras del cliente autenticado; restringe acceso a administradores."""
    if not session.get('cliente_id'):
        return redirect(url_for('ingreso', next=url_for('compras.mis_compras')))

    if session.get('rol') == 'ADMINISTRADOR':
        abort(403)

    compras = listar_compras_cliente(session['cliente_id'])
    return render_template('mis_compras.html', compras=compras)
