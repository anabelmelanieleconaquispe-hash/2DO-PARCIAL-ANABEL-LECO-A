from flask import Blueprint, render_template, request, redirect
from Blueprintapp import db
from Blueprintapp.models import Cliente

bp_clientes = Blueprint('bp_clientes', __name__)

@bp_clientes.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nuevo = Cliente(nombre=request.form.get('nombre'), telefono=request.form.get('telefono'))
        db.session.add(nuevo)
        db.session.commit()
        return redirect('/clientes/')
    
    clientes = Cliente.query.all()
    return render_template('clientes.html', clientes=clientes)

@bp_clientes.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    c = Cliente.query.get_or_404(id)
    c.nombre = request.form.get('nombre')
    c.telefono = request.form.get('telefono')
    db.session.commit()
    return redirect('/clientes/')

@bp_clientes.route('/eliminar/<int:id>')
def eliminar(id):
    c = Cliente.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return redirect('/clientes/')