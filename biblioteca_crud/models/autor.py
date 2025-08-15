from biblioteca_crud.database import db

class Autor(db.Model):
    __tablename__ = 'autores'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    nacionalidade = db.Column(db.String(50))
    nascimento = db.Column(db.String(10))
    livros = db.relationship('Livro', backref='autor', lazy=True)