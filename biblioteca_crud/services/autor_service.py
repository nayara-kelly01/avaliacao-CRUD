from biblioteca_crud.repositories.autor_repository import AutorRepository
from biblioteca_crud.models.autor import Autor

class AutorService:
    @staticmethod
    def listar():
        return AutorRepository.get_all()

    @staticmethod
    def buscar_por_id(autor_id):
        return AutorRepository.get_by_id(autor_id)

    @staticmethod
    def criar(nome, nacionalidade, nascimento):
        autor = Autor(nome=nome, nacionalidade=nacionalidade, nascimento=nascimento)
        AutorRepository.add(autor)

    @staticmethod
    def atualizar(autor, nome, nacionalidade, nascimento):
        autor.nome = nome
        autor.nacionalidade = nacionalidade
        autor.nascimento = nascimento
        AutorRepository.update()

    @staticmethod
    def deletar(autor):
        AutorRepository.delete(autor)