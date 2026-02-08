"""
Rotas principais da interface web
"""

from flask import Blueprint, render_template
from models.resultado_model import buscar_todos_resultados
from services.desdobramento_service import contar_total_jogos

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Página principal com todos os resultados"""
    resultados = buscar_todos_resultados()
    return render_template('index.html', resultados=resultados)

@main_bp.route('/jogos')
def jogos():
    """Página de geração de jogos"""
    total_jogos = contar_total_jogos()
    return render_template('jogos.html', total_jogos=total_jogos)