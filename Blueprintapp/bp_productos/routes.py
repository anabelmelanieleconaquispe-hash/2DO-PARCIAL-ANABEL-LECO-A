from flask import Blueprint, render_template, request, redirect
from Blueprintapp import db
from Blueprintapp.models import Producto

bp_productos = Blueprint('bp_productos', __name__)

@bp_productos.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nuevo = Producto(
            nombre=request.form.get('nombre'),
            precio=float(request.form.get('precio')),
            stock=int(request.form.get('stock'))
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect('/productos/')
    
    productos = Producto.query.all()
    return render_template('productos.html', productos=productos)

@bp_productos.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    p = Producto.query.get_or_404(id)
    p.nombre = request.form.get('nombre')
    p.precio = float(request.form.get('precio'))
    p.stock = int(request.form.get('stock'))
    db.session.commit()
    return redirect('/productos/')

@bp_productos.route('/eliminar/<int:id>')
def eliminar(id):
    p = Producto.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect('/productos/')