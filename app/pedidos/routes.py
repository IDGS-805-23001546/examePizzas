from flask import render_template, request, redirect, url_for, flash, session
from app.pedidos import pedidos_bp
from app.pedidos.forms import PedidoForm
from app.models import Cliente, Pedido, Pizza, DetallePedido
from app import db
from datetime import date
from sqlalchemy import func

PRECIOS_TAMANO = {'Chica': 40, 'Mediana': 80, 'Grande': 120}
PRECIO_INGREDIENTE = 10

@pedidos_bp.route('/quitar/<int:index>')
def quitar_item(index):
    carrito = session.get('carrito', [])
    if 0 <= index < len(carrito):
        carrito.pop(index)
        session['carrito'] = carrito
        flash('Pizza eliminada del pedido.', 'warning')
    return redirect(url_for('pedidos.index'))

@pedidos_bp.route('/index', methods=['GET', 'POST'])
def index():
    form = PedidoForm()
    carrito = session.get('carrito', [])

    if request.method == 'POST':
        if form.agregar.data and form.validate():
            tamano = form.tamano.data
            ingredientes = form.ingredientes.data
            num_pizzas = form.num_pizzas.data
            precio_base = PRECIOS_TAMANO.get(tamano, 0)
            precio_ing = len(ingredientes) * PRECIO_INGREDIENTE
            subtotal = (precio_base + precio_ing) * num_pizzas
            item = {
                'tamano': tamano,
                'ingredientes': ', '.join(ingredientes) if ingredientes else 'Sin ingredientes',
                'num_pizzas': num_pizzas,
                'subtotal': subtotal
            }
            carrito.append(item)
            session['carrito'] = carrito
            session['cliente'] = {
                'nombre': form.nombre.data,
                'direccion': form.direccion.data,
                'telefono': form.telefono.data,
                'fecha': form.fecha.data.isoformat()
            }
            flash('Pizza agregada al pedido.', 'success')
            return redirect(url_for('pedidos.index'))

        if form.quitar.data:
            if carrito:
                carrito.pop()
                session['carrito'] = carrito
                flash('Última pizza eliminada.', 'warning')
            else:
                flash('No hay pizzas que eliminar.', 'danger')
            return redirect(url_for('pedidos.index'))

        if form.terminar.data:
            if not carrito:
                flash('No hay pizzas en el pedido.', 'danger')
                return redirect(url_for('pedidos.index'))

            cliente_data = session.get('cliente', {})
            total = sum(item['subtotal'] for item in carrito)

            cliente = Cliente(
                nombre=cliente_data.get('nombre'),
                direccion=cliente_data.get('direccion'),
                telefono=cliente_data.get('telefono')
            )
            db.session.add(cliente)
            db.session.flush()

            fecha_pedido = date.fromisoformat(cliente_data.get('fecha'))
            pedido = Pedido(id_cliente=cliente.id_cliente, fecha=fecha_pedido, total=total)
            db.session.add(pedido)
            db.session.flush()

            for item in carrito:
                pizza = Pizza.query.filter_by(
                    tamano=item['tamano'],
                    ingredientes=item['ingredientes']
                ).first()
                if not pizza:
                    precio_base = PRECIOS_TAMANO.get(item['tamano'], 0)
                    ing_list = item['ingredientes'].split(', ') if item['ingredientes'] != 'Sin ingredientes' else []
                    pizza = Pizza(
                        tamano=item['tamano'],
                        ingredientes=item['ingredientes'],
                        precio=precio_base + len(ing_list) * PRECIO_INGREDIENTE
                    )
                    db.session.add(pizza)
                    db.session.flush()

                detalle = DetallePedido(
                    id_pedido=pedido.id_pedido,
                    id_pizza=pizza.id_pizza,
                    cantidad=item['num_pizzas'],
                    subtotal=item['subtotal']
                )
                db.session.add(detalle)

            db.session.commit()
            session.pop('carrito', None)
            session.pop('cliente', None)
            flash(f'¡Pedido registrado! Total a pagar: ${total:.2f}', 'success')
            return redirect(url_for('pedidos.index'))

    # Ventas de hoy
    hoy = date.today()
    ventas_hoy = db.session.query(
        Cliente.nombre,
        Pedido.total
    ).join(Pedido, Pedido.id_cliente == Cliente.id_cliente)\
     .filter(Pedido.fecha == hoy)\
     .all()
    total_hoy = sum(v.total for v in ventas_hoy)

    return render_template('pedidos/index.html',
                           form=form,
                           carrito=carrito,
                           ventas_hoy=ventas_hoy,
                           total_hoy=total_hoy,
                           hoy=hoy)
    
    