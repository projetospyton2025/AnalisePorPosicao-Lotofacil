"""
Service principal para lógica de negócio da Lotofácil
Conferência de jogos, estatísticas, etc.
"""

from models.resultado_model import buscar_todos_resultados, buscar_resultado_por_numero

def conferir_jogo(jogo, numero_concurso):
    """
    Confere um jogo com o resultado de um concurso
    
    Args:
        jogo (list): Lista de 15 números
        numero_concurso (int): Número do concurso
    
    Returns:
        dict: Resultado da conferência
    """
    resultado = buscar_resultado_por_numero(numero_concurso)
    if not resultado:
        return {'erro': 'Concurso não encontrado'}
    
    import json
    dezenas_sorteadas = json.loads(resultado['lista_dezenas'])
    dezenas_sorteadas = [int(d) for d in dezenas_sorteadas]
    
    acertos = set(jogo) & set(dezenas_sorteadas)
    total_acertos = len(acertos)
    
    return {
        'concurso': numero_concurso,
        'total_acertos': total_acertos,
        'acertos': sorted(list(acertos)),
        'jogo': jogo,
        'resultado': dezenas_sorteadas
    }

def estatisticas_gerais():
    """
    Calcula estatísticas gerais dos resultados
    
    Returns:
        dict: Estatísticas
    """
    resultados = buscar_todos_resultados()
    
    if not resultados:
        return {'total_concursos': 0}
    
    return {
        'total_concursos': len(resultados),
        'ultimo_concurso': resultados[0]['numero'] if resultados else 0,
        'primeiro_concurso': resultados[-1]['numero'] if resultados else 0
    }