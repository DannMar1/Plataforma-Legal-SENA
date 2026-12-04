# ═══════════════════════════════════════════════════════════
# ARCHIVO:    detalle_plantilla.py
# FUNCIÓN:    Controlador del módulo "Detalle de Plantilla"
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════

import os
import traceback

from flask import Blueprint, render_template, session, url_for  # type: ignore

from database.config import RUTA_PORTADAS
from logic.compra import plantilla_comprada_por
from logic.plantilla import ERROR_BD, Plantilla

detalle_plantilla_bp = Blueprint(
    'detalle_plantilla',
    __name__,
    url_prefix='/plantilla',
)

# Imagen institucional usada cuando la portada no existe en disco (RF08).
IMAGEN_INSTITUCIONAL = 'img/logo/logo.svg'

# Mensajes de respuesta del módulo.
MSJ_DOCUMENTO_NO_DISPONIBLE = "Documento no disponible"
MSJ_ERROR_CONSULTA = (
    "No fue posible consultar la plantilla. Intente nuevamente o comuníquese con soporte"
)


def _portada_en_disco(nombre_portada):
    """Comprueba de forma segura si el archivo de portada existe dentro de RUTA_PORTADAS."""
    nombre_limpio = os.path.basename(str(nombre_portada or '').strip())
    if not nombre_limpio:
        return False
    ruta_portada = os.path.join(RUTA_PORTADAS, nombre_limpio)
    return os.path.isfile(ruta_portada)


def _renderizar_no_disponible(mensaje, codigo_http):
    """Renderiza la vista de detalle con aviso de no disponibilidad y el código HTTP indicado."""
    return (
        render_template(
            'detalle_plantilla.html',
            plantilla=None,
            portada_existe=False,
            imagen_institucional=IMAGEN_INSTITUCIONAL,
            no_disponible=True,
            mensaje_aviso=mensaje,
            url_tienda=url_for('inicio'),
        ),
        codigo_http,
    )


@detalle_plantilla_bp.route('/<int:id>', methods=['GET'])
def ver_detalle(id):
    """Muestra el detalle público de una plantilla activa sin exigir inicio de sesión (RF01, RF07, RF08)."""
    try:
        ok, resultado = Plantilla.obtener_detalle_activo(id)

        if not ok:
            if resultado == ERROR_BD:
                return _renderizar_no_disponible(MSJ_ERROR_CONSULTA, 500)
            return _renderizar_no_disponible(MSJ_DOCUMENTO_NO_DISPONIBLE, 404)

        portada_existe = _portada_en_disco(resultado.get('portada'))
        sesion_iniciada = bool(session.get('cliente_id'))
        ya_comprada = (
            plantilla_comprada_por(session['cliente_id'], id)
            if sesion_iniciada
            else False
        )
        url_login = (
            None
            if sesion_iniciada
            else url_for('ingreso', next=url_for('detalle_plantilla.ver_detalle', id=id))
        )

        return render_template(
            'detalle_plantilla.html',
            plantilla=resultado,
            portada_existe=portada_existe,
            imagen_institucional=IMAGEN_INSTITUCIONAL,
            no_disponible=False,
            mensaje_aviso=None,
            url_tienda=url_for('inicio'),
            sesion_iniciada=sesion_iniciada,
            ya_comprada=ya_comprada,
            url_login=url_login,
        )

    except Exception:
        print("# Error inesperado al consultar detalle de plantilla")
        traceback.print_exc()
        return _renderizar_no_disponible(MSJ_ERROR_CONSULTA, 500)
