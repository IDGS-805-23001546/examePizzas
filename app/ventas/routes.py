from flask import render_template, request
from app.ventas import ventas_bp
from app.ventas.forms import VentaDiaForm, VentaMesForm, DIAS, MESES
from app.models import Pedido, Cliente, DetallePedido, Pizza
from app import db
from sqlalchemy import func

@ventas_bp.route('/', methods=['GET', 'POST'])
def index():
    form_dia = VentaDiaForm()
    form_mes = VentaMesForm()
    resultados_dia = None
    resultados_mes = None
    total_dia = None
    total_mes = None
    dia_buscado = None
    mes_buscado = None

    if request.method == 'POST':

        # Buscar por día
        if form_dia.buscar_dia.data and form_dia.validate():
            dia_texto = form_dia.dia.data.lower().strip()
            dia_buscado = dia_texto
            if dia_texto in DIAS:
                num_dia = DIAS.index(dia_texto)
                mysql_dia = (num_dia + 2) % 7 or 7

                resultados_dia = db.session.query(
                    Cliente.nombre,
                    Pedido.fecha,
                    Pedido.total,
                    Pedido.id_pedido
                ).join(Pedido, Pedido.id_cliente == Cliente.id_cliente)\
                 .filter(func.dayofweek(Pedido.fecha) == mysql_dia)\
                 .all()

                total_dia = sum(r.total for r in resultados_dia)

        # Buscar por mes
        if form_mes.buscar_mes.data and form_mes.validate():
            mes_texto = form_mes.mes.data.lower().strip()
            mes_buscado = mes_texto
            if mes_texto in MESES:
                num_mes = MESES.index(mes_texto) + 1

                resultados_mes = db.session.query(
                    Cliente.nombre,
                    Pedido.fecha,
                    Pedido.total,
                    Pedido.id_pedido
                ).join(Pedido, Pedido.id_cliente == Cliente.id_cliente)\
                 .filter(func.month(Pedido.fecha) == num_mes)\
                 .all()

                total_mes = sum(r.total for r in resultados_mes)

    return render_template('ventas/index.html',
                           form_dia=form_dia,
                           form_mes=form_mes,
                           resultados_dia=resultados_dia,
                           resultados_mes=resultados_mes,
                           total_dia=total_dia,
                           total_mes=total_mes,
                           dia_buscado=dia_buscado,
                           mes_buscado=mes_buscado)

@ventas_bp.route('/detalle/<int:id_pedido>')
def detalle(id_pedido):
    pedido = Pedido.query.get_or_404(id_pedido)
    detalles = db.session.query(
        DetallePedido, Pizza
    ).join(Pizza, Pizza.id_pizza == DetallePedido.id_pizza)\
     .filter(DetallePedido.id_pedido == id_pedido).all()
    return render_template('ventas/detalle.html', pedido=pedido, detalles=detalles)