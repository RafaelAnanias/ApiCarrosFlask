from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Inicializa a extensão do SQLAlchemy
db = SQLAlchemy()

def create_app(config_class=Config):
    """Fábrica de aplicação."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializa o db com a aplicação
    db.init_app(app)

    # Importa e registra as rotas
    from app import routes
    app.register_blueprint(routes.bp) # Vamos usar um Blueprint para organizar

    return app