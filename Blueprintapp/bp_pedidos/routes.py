from flask import Blueprint, render_template, request, redirect
from Blueprintapp import db
from Blueprintapp.models import Pedido, Cliente, Producto

bp_pedidos = Blueprint('bp_pedidos', __name__)

@bp_pedidos.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Aquí se reciben las llaves foráneas elegidas en los selectores del HTML
        nuevo = Pedido(
            monto=int(request.form.get('monto')),
            producto_id=int(request.form.get('producto_id')),
            cliente_id=int(request.form.get('cliente_id'))
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect('/pedidos/')
    
    # ESTO CUMPLE LAS RELACIONES: Jalamos los datos de las tres tablas para cruzarlos en la vista
    pedidos = Pedido.query.all()
    clientes = Cliente.query.all()
    productos = Producto.query.all()
    return render_template('pedidos.html', pedidos=pedidos, clientes=clientes, productos=productos)

@bp_pedidos.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    ped = Pedido.query.get_or_404(id)
    ped.cliente_id = int(request.form.get('cliente_id'))
    ped.producto_id = int(request.form.get('producto_id'))
    ped.monto = int(request.form.get('monto'))
    db.session.commit()
    return redirect('/pedidos/')

@bp_pedidos.route('/eliminar/<int:id>')
def eliminar(id):
    ped = Pedido.query.get_or_404(id)
    db.session.delete(ped)
    db.session.commit()
    return redirect('/pedidos/')