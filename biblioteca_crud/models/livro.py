from biblioteca_crud.database import db

class Livro(db.Model):
    __tablename__ = 'livros'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    ano = db.Column(db.String(4))
    genero = db.Column(db.String(50))
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'), nullable=False)