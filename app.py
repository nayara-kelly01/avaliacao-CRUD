import os
from flask import Flask, redirect, url_for
from biblioteca_crud.config import Config
from biblioteca_crud.database import db
from biblioteca_crud.routes.autor_routes import bp_autor
from biblioteca_crud.routes.livro_routes import bp_livro

def create_app():
    app = Flask(
        __name__,
        template_folder=os.path.join('biblioteca_crud', 'templates')  # 👈 define caminho correto
    )
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(bp_autor)
    app.register_blueprint(bp_livro)

    @app.route('/')
    def index():
        return redirect(url_for('livro.listar'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
