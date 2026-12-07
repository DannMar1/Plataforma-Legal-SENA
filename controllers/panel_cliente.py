# ═══════════════════════════════════════════════════════════
# ARCHIVO:    panel_cliente.py
# FUNCIÓN:    Controlador del módulo "Panel de Compra del Cliente" (Mis compras)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

import os

from flask import (  # type: ignore
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)

from database.config import RUTA_WORD_PRIVADA
from logic.panel_cliente import (
    guardar_valoracion,
    listar_historial_cliente,
    obtener_compra_para_descarga,
    verificar_cliente_activo,
)

panel_cliente_bp = Blueprint('panel_cliente', __name__)  # RN11

FILTROS_VALIDOS = ('todas', 'aprobadas', 'no_aprobadas')


def _validar_acceso_cliente():
    """Valida sesión activa, rol exacto 'CLIENTE' y estado 'ACTIVO' en servidor."""  # RN01, RN02, RN03
    cliente_id = session.get('cliente_id')
    if not cliente_id:
        return None, redirect(url_for('ingreso', next=url_for('panel_cliente.mis_compras')))

    rol_sesion = session.get('rol')
    if rol_sesion == 'ADMINISTRADOR':
        return None, redirect(url_for('catalogo.listado'))

    es_valido, rol_bd = verificar_cliente_activo(cliente_id)
    if not es_valido:
        if rol_bd == 'ADMINISTRADOR':
            return None, redirect(url_for('catalogo.listado'))
        session.clear()
        return None, redirect(url_for('ingreso', next=url_for('panel_cliente.mis_compras')))

    return cliente_id, None


@panel_cliente_bp.route('/mis-compras', methods=['GET'])
def mis_compras():
    """Lista el historial personal de compras del cliente con filtros por estado."""  # RN01, RN04, RN05
    cliente_id, redir = _validar_acceso_cliente()
    if redir is not None:
        return redir

    filtro = request.args.get('filtro', 'todas').strip().lower()
    if filtro not in FILTROS_VALIDOS:
        filtro = 'todas'

    ok, resultado = listar_historial_cliente(cliente_id, filtro=filtro)
    error_bd = None if ok else 'No fue posible cargar tu historial de compras. Intenta nuevamente.'
    compras = resultado if ok else []

    return render_template(
        'mis_compras.html',
        compras=compras,
        filtro_actual=filtro,
        error_bd=error_bd,
    )


@panel_cliente_bp.route('/mis-compras/descargar/<int:id_compra>', methods=['GET'])
def descargar_compra(id_compra):
    """Sirve el archivo .docx de una compra aprobada mediante send_from_directory."""  # RN03, RN06, RN07, RN08, RN09
    cliente_id, redir = _validar_acceso_cliente()
    if redir is not None:
        return redir

    estado_op, datos = obtener_compra_para_descarga(id_compra, cliente_id)
    if estado_op in ('NO_EXISTE', 'NO_AUTORIZADO'):
        abort(403 if estado_op == 'NO_AUTORIZADO' else 404, description='Acceso no autorizado.')
    if estado_op == 'NO_APROBADA':
        flash('Solo puedes descargar documentos de compras aprobadas.', 'excepcion')
        return redirect(url_for('panel_cliente.mis_compras'))
    if estado_op != 'OK' or not datos:
        flash('No fue posible procesar la descarga. Intenta nuevamente.', 'excepcion')
        return redirect(url_for('panel_cliente.mis_compras'))

    nombre_archivo = os.path.basename(str(datos.get('archivo_word') or '').strip())
    ruta_word = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
    if not nombre_archivo or not os.path.isfile(ruta_word):  # RN07, RN09
        flash('El archivo del documento no se encuentra disponible en este momento.', 'excepcion')
        return redirect(url_for('panel_cliente.mis_compras'))

    return send_from_directory(
        RUTA_WORD_PRIVADA,
        nombre_archivo,
        as_attachment=True,
        download_name=f"{datos['plantilla_nombre']}.docx",
    )


@panel_cliente_bp.route('/mis-compras/valorar/<int:plantilla_id>', methods=['POST'])
def valorar_compra(plantilla_id):
    """Registra o actualiza la valoración (1..5) de una plantilla adquirida."""  # RN10
    cliente_id, redir = _validar_acceso_cliente()
    if redir is not None:
        return redir

    puntaje = request.form.get('puntaje')
    ok, codigo = guardar_valoracion(cliente_id, plantilla_id, puntaje)
    if not ok:
        if codigo == 'NO_AUTORIZADO':
            abort(403)
        flash('Selecciona una calificación válida entre 1 y 5 estrellas.', 'excepcion')
        return redirect(url_for('panel_cliente.mis_compras'))

    flash('Tu valoración fue guardada correctamente.', 'exito')
    return redirect(url_for('panel_cliente.mis_compras'))
