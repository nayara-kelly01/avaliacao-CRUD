from flask import Blueprint, render_template, request, redirect, url_for
from biblioteca_crud.services.autor_service import AutorService

bp_autor = Blueprint('autor', __name__, url_prefix='/autores')

@bp_autor.route('/')
def listar():
    autores = AutorService.listar()
    return render_template('autor/listar.html', autores=autores)

@bp_autor.route('/criar', methods=['GET', 'POST'])
def criar():
    if request.method == 'POST':
        AutorService.criar(
            nome=request.form['nome'],
            nacionalidade=request.form['nacionalidade'],
            nascimento=request.form['nascimento']
        )
        return redirect(url_for('autor.listar'))
    return render_template('autor/criar.html')

@bp_autor.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    autor = AutorService.buscar_por_id(id)
    if request.method == 'POST':
        AutorService.atualizar(
            autor,
            nome=request.form['nome'],
            nacionalidade=request.form['nacionalidade'],
            nascimento=request.form['nascimento']
        )
        return redirect(url_for('autor.listar'))
    return render_template('autor/editar.html', autor=autor)

@bp_autor.route('/deletar/<int:id>', methods=['GET', 'POST'])
def deletar(id):
    autor = AutorService.buscar_por_id(id)
    if request.method == 'POST':
        AutorService.deletar(autor)
        return redirect(url_for('autor.listar'))
    return render_template('autor/deletar.html', autor=autor)