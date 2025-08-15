from biblioteca_crud.repositories.livro_respository import LivroRepository
from biblioteca_crud.models.livro import Livro

class LivroService:
    @staticmethod
    def listar():
        return LivroRepository.get_all()

    @staticmethod
    def buscar_por_id(livro_id):
        return LivroRepository.get_by_id(livro_id)

    @staticmethod
    def criar(titulo, ano, genero, autor_id):
        livro = Livro(titulo=titulo, ano=ano, genero=genero, autor_id=autor_id)
        LivroRepository.add(livro)

    @staticmethod
    def atualizar(livro, titulo, ano, genero, autor_id):
        livro.titulo = titulo
        livro.ano = ano
        livro.genero = genero
        livro.autor_id = autor_id
        LivroRepository.update()

    @staticmethod
    def deletar(livro):
        LivroRepository.delete(livro)