"""
Aplicação Flask - Sistema Lotofácil
Arquitetura modular com Blueprints
Servidor: localhost:5053
"""

from flask import Flask
from config import Config
from models.resultado_model import criar_tabela
from routes.main_routes import main_bp
from routes.api_routes import api_bp

def create_app():
    """Factory pattern para criação da aplicação Flask"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Inicializar banco de dados
    criar_tabela()
    
    # Registrar Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("🚀 Sistema Lotofácil iniciado em http://localhost:5053")
    app.run(host='0.0.0.0', port=5053, debug=True)