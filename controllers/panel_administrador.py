import csv
from datetime import datetime
from functools import wraps
import io

from flask import (  # type: ignore
    Blueprint,
    Response,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from logic.panel_administrador import (
    ESTADOS_FILTRO_VALIDOS,
    listar_compras_admin,
    obtener_resumen_ventas,
)

panel_admin_bp = Blueprint('panel_admin', __name__, url_prefix='/panel-administrador')

MSJ_ERROR_MODULO = "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte"
MSJ_ERROR_CONSULTA = "No fue posible consultar las compras. Intente nuevamente o comuníquese con soporte"
MSJ_INFORME_VACIO = "No hay compras disponibles para generar el informe con los filtros actuales"


def _requiere_admin(funcion):
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        if not session.get('cliente_id') or session.get('rol') != 'ADMINISTRADOR':
            return redirect(url_for('ingreso'))
        return funcion(*args, **kwargs)
    return envoltura


def _formatear_monto(valor):
    return "$ " + format(int(valor), ',').replace(',', '.')


def _formatear_fecha(fecha_raw):
    texto = str(fecha_raw or '').strip()
    if len(texto) >= 16:
        return f"{texto[8:10]}/{texto[5:7]}/{texto[0:4]} {texto[11:16]}"
    if len(texto) >= 10:
        return f"{texto[8:10]}/{texto[5:7]}/{texto[0:4]} 00:00"
    return texto


def _preparar_filas(compras):
    filas = []
    for c in compras:
        filas.append({
            'id': c['id'],
            'fecha_texto': _formatear_fecha(c['fecha_hora']),
            'cliente': c['cliente_nombre'],
            'correo': c['cliente_correo'],
            'plantilla': c['plantilla_nombre'],
            'monto_texto': _formatear_monto(c['precio']),
            'estado_codigo': c['estado_codigo'],
            'estado_texto': c['estado_texto'],
        })
    return filas


@panel_admin_bp.route('/', methods=['GET'])
@_requiere_admin
def panel():
    q = request.args.get('q', '').strip()
    estado = request.args.get('estado', 'Todos').strip()
    if estado not in ESTADOS_FILTRO_VALIDOS:
        estado = 'Todos'

    try:
        ok_resumen, resumen = obtener_resumen_ventas()
        ok_lista, compras = listar_compras_admin(q=q, estado=estado)
    except Exception:
        return render_template(
            'panel_administrador.html',
            error_modulo=MSJ_ERROR_MODULO,
            resumen={'total_recaudado_texto': '$ 0', 'aprobadas': 0, 'no_aprobadas': 0, 'total_registros': 0},
            compras=[],
            q=q,
            estado=estado,
            hay_filtros=bool(q or estado != 'Todos'),
        )

    if not ok_resumen or not ok_lista:
        return render_template(
            'panel_administrador.html',
            error_consulta=MSJ_ERROR_CONSULTA,
            resumen={'total_recaudado_texto': '$ 0', 'aprobadas': 0, 'no_aprobadas': 0, 'total_registros': 0},
            compras=[],
            q=q,
            estado=estado,
            hay_filtros=bool(q or estado != 'Todos'),
        )

    resumen_vista = {
        'total_recaudado_texto': _formatear_monto(resumen['total_recaudado']),
        'aprobadas': resumen['aprobadas'],
        'no_aprobadas': resumen['no_aprobadas'],
        'total_registros': resumen['total_registros'],
    }
    return render_template(
        'panel_administrador.html',
        resumen=resumen_vista,
        compras=_preparar_filas(compras),
        q=q,
        estado=estado,
        hay_filtros=bool(q or estado != 'Todos'),
    )


@panel_admin_bp.route('/informe', methods=['GET'])
@_requiere_admin
def generar_informe():
    q = request.args.get('q', '').strip()
    estado = request.args.get('estado', 'Todos').strip()
    if estado not in ESTADOS_FILTRO_VALIDOS:
        estado = 'Todos'

    ok_lista, compras = listar_compras_admin(q=q, estado=estado)
    if not ok_lista:
        flash(MSJ_ERROR_CONSULTA, 'excepcion')
        return redirect(url_for('panel_admin.panel', q=q, estado=estado))

    if not compras:
        flash(MSJ_INFORME_VACIO, 'excepcion')
        return redirect(url_for('panel_admin.panel', q=q, estado=estado))

    total_aprobado = sum(c['precio'] for c in compras if c['estado_codigo'] == 'APROBADA')
    cant_aprobadas = sum(1 for c in compras if c['estado_codigo'] == 'APROBADA')
    cant_no_aprobadas = sum(1 for c in compras if c['estado_codigo'] == 'NO_APROBADA')
    cant_error = sum(1 for c in compras if c['estado_codigo'] == 'ERROR_SERVIDOR')

    buffer = io.StringIO()
    escritor = csv.writer(buffer, delimiter=';')
    escritor.writerow(['Legalis — Informe de Ventas'])
    escritor.writerow(['Fecha de generación', datetime.now().strftime('%d/%m/%Y %H:%M')])
    escritor.writerow([])
    escritor.writerow(['Resumen por estado', 'Cantidad', 'Total recaudado'])
    escritor.writerow(['APROBADA', cant_aprobadas, _formatear_monto(total_aprobado)])
    escritor.writerow(['NO APROBADA', cant_no_aprobadas, '$ 0'])
    escritor.writerow(['ERROR DE SERVIDOR', cant_error, '$ 0'])
    escritor.writerow([])
    escritor.writerow(['Código de transacción', 'Fecha y hora', 'Cliente', 'Correo', 'Plantilla adquirida', 'Monto', 'Estado'])

    for fila in _preparar_filas(compras):
        escritor.writerow([
            fila['id'],
            fila['fecha_texto'],
            fila['cliente'],
            fila['correo'],
            fila['plantilla'],
            fila['monto_texto'],
            fila['estado_texto'],
        ])

    contenido_csv = '\ufeff' + buffer.getvalue()
    return Response(
        contenido_csv.encode('utf-8'),
        mimetype='text/csv; charset=utf-8',
        headers={'Content-Disposition': 'attachment; filename=informe_ventas_legalis.csv'},
    )
