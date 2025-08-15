from flask import Blueprint, render_template, request, redirect, url_for
from biblioteca_crud.services.livro_service import LivroService
from biblioteca_crud.services.autor_service import AutorService

bp_livro = Blueprint('livro', __name__, url_prefix='/livros')

@bp_livro.route('/')
def listar():
    livros = LivroService.listar()
    return render_template('livro/listar.html', livros=livros)

@bp_livro.route('/criar', methods=['GET', 'POST'])
def criar():
    autores = AutorService.listar()
    if request.method == 'POST':
        LivroService.criar(
            titulo=request.form['titulo'],
            ano=request.form['ano'],
            genero=request.form['genero'],
            autor_id=request.form['autor_id']
        )
        return redirect(url_for('livro.listar'))
    return render_template('livro/criar.html', autores=autores)

@bp_livro.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    livro = LivroService.buscar_por_id(id)
    autores = AutorService.listar()
    if request.method == 'POST':
        LivroService.atualizar(
            livro,
            titulo=request.form['titulo'],
            ano=request.form['ano'],
            genero=request.form['genero'],
            autor_id=request.form['autor_id']
        )
        return redirect(url_for('livro.listar'))
    return render_template('livro/editar.html', livro=livro, autores=autores)

@bp_livro.route('/deletar/<int:id>', methods=['GET', 'POST'])
def deletar(id):
    livro = LivroService.buscar_por_id(id)
    if request.method == 'POST':
        LivroService.deletar(livro)
        return redirect(url_for('livro.listar'))
    return render_template('livro/deletar.html', livro=livro)