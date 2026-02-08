"""
Service para integração com API oficial da Caixa
Busca e atualização de resultados
"""

import requests
from config import Config
from models.resultado_model import salvar_resultado, contar_resultados

def buscar_ultimo_resultado():
    """
    Busca o último resultado da Lotofácil na API da Caixa
    
    Returns:
        dict: Dados do último concurso ou None em caso de erro
    """
    try:
        response = requests.get(Config.API_CAIXA_URL, timeout=10)
        response.raise_for_status()
        dados = response.json()
        
        # Salvar no banco
        salvar_resultado(dados)
        
        return dados
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar último resultado: {e}")
        return None

def buscar_resultado_especifico(numero_concurso):
    """
    Busca resultado específico por número do concurso
    
    Args:
        numero_concurso (int): Número do concurso
    
    Returns:
        dict: Dados do concurso ou None
    """
    try:
        url = f"{Config.API_CAIXA_URL}/{numero_concurso}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        dados = response.json()
        
        # Salvar no banco
        salvar_resultado(dados)
        
        return dados
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar concurso {numero_concurso}: {e}")
        return None

def atualizar_base_completa():
    """
    Atualiza base de dados com todos os concursos
    Busca apenas concursos que ainda não existem no banco
    
    Returns:
        dict: Estatísticas da atualização
    """
    print("🔄 Iniciando atualização da base de dados...")
    
    # Buscar último concurso para saber até onde ir
    ultimo = buscar_ultimo_resultado()
    if not ultimo:
        return {'erro': 'Não foi possível conectar à API'}
    
    ultimo_numero = ultimo['numero']
    total_antes = contar_resultados()
    novos = 0
    erros = 0
    
    # Buscar do concurso 1 até o último
    for numero in range(1, ultimo_numero + 1):
        resultado = buscar_resultado_especifico(numero)
        if resultado:
            if salvar_resultado(resultado):
                novos += 1
                print(f"✅ Concurso {numero} salvo")
        else:
            erros += 1
        
        # Feedback a cada 100 concursos
        if numero % 100 == 0:
            print(f"📊 Progresso: {numero}/{ultimo_numero}")
    
    total_depois = contar_resultados()
    
    estatisticas = {
        'total_concursos': ultimo_numero,
        'ja_existiam': total_antes,
        'novos_inseridos': novos,
        'erros': erros,
        'total_final': total_depois
    }
    
    print(f"✅ Atualização concluída: {novos} novos registros")
    return estatisticas