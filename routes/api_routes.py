"""
Rotas da API REST
"""

from flask import Blueprint, jsonify, request
from services.api_caixa_service import buscar_ultimo_resultado, atualizar_base_completa
from services.desdobramento_service import gerar_todos_jogos, formatar_jogo_visual
from services.lotofacil_service import conferir_jogo
from models.resultado_model import buscar_todos_resultados

api_bp = Blueprint('api', __name__)

@api_bp.route('/atualizar', methods=['POST'])
def atualizar():
    """Atualiza base de dados com resultados da API Caixa"""
    estatisticas = atualizar_base_completa()
    return jsonify(estatisticas)

@api_bp.route('/ultimo-resultado')
def ultimo_resultado():
    """Retorna último resultado da Lotofácil"""
    resultado = buscar_ultimo_resultado()
    return jsonify(resultado) if resultado else jsonify({'erro': 'Não disponível'}), 500

@api_bp.route('/resultados')
def listar_resultados():
    """Lista todos os resultados do banco"""
    resultados = buscar_todos_resultados()
    return jsonify(resultados)

@api_bp.route('/gerar-jogos')
def gerar_jogos():
    """Gera todos os jogos com padrão 3-3-3-3-3"""
    limite = request.args.get('limite', type=int, default=10)
    jogos = gerar_todos_jogos()[:limite]
    
    jogos_formatados = [
        {
            'numero': idx + 1,
            'dezenas': jogo,
            'visual': formatar_jogo_visual(jogo)
        }
        for idx, jogo in enumerate(jogos)
    ]
    
    return jsonify({
        'total_possivel': len(gerar_todos_jogos()),
        'retornados': len(jogos_formatados),
        'jogos': jogos_formatados
    })

@api_bp.route('/conferir', methods=['POST'])
def conferir():
    """Confere um jogo com resultado de um concurso"""
    dados = request.get_json()
    jogo = dados.get('jogo')
    concurso = dados.get('concurso')
    
    if not jogo or not concurso:
        return jsonify({'erro': 'Parâmetros inválidos'}), 400
    
    resultado = conferir_jogo(jogo, concurso)
    return jsonify(resultado)