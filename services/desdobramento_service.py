"""
Service para geração de jogos usando desdobramento matemático
Padrão obrigatório: 3-3-3-3-3 (3 dezenas de cada bloco)
"""

from itertools import combinations
from config import Config

def gerar_combinacoes_bloco(bloco):
    """
    Gera todas as combinações C(5,3) de um bloco
    
    Args:
        bloco (list): Lista com 5 números do bloco
    
    Returns:
        list: Lista de tuplas com as combinações
    """
    return list(combinations(bloco, Config.DEZENAS_POR_BLOCO))

def gerar_todos_jogos():
    """
    Gera todos os jogos possíveis com o padrão 3-3-3-3-3
    
    Returns:
        list: Lista de jogos (cada jogo é uma lista de 15 números)
    """
    blocos = Config.BLOCOS_LOTOFACIL
    
    # Gerar combinações de cada bloco
    comb_bloco1 = gerar_combinacoes_bloco(blocos['bloco_1'])
    comb_bloco2 = gerar_combinacoes_bloco(blocos['bloco_2'])
    comb_bloco3 = gerar_combinacoes_bloco(blocos['bloco_3'])
    comb_bloco4 = gerar_combinacoes_bloco(blocos['bloco_4'])
    comb_bloco5 = gerar_combinacoes_bloco(blocos['bloco_5'])
    
    jogos = []
    
    # Desdobramento: combinar todas as possibilidades
    for c1 in comb_bloco1:
        for c2 in comb_bloco2:
            for c3 in comb_bloco3:
                for c4 in comb_bloco4:
                    for c5 in comb_bloco5:
                        # Montar jogo com 15 dezenas
                        jogo = sorted(list(c1) + list(c2) + list(c3) + list(c4) + list(c5))
                        jogos.append(jogo)
    
    return jogos

def contar_total_jogos():
    """
    Calcula o total de jogos possíveis com o desdobramento
    C(5,3) = 10 combinações por bloco
    Total = 10 × 10 × 10 × 10 × 10 = 100.000 jogos
    
    Returns:
        int: Total de jogos
    """
    comb_por_bloco = len(list(combinations(range(5), 3)))  # C(5,3) = 10
    return comb_por_bloco ** 5  # 10^5 = 100.000

def formatar_jogo_visual(jogo):
    """
    Formata jogo para visualização com blocos separados
    
    Args:
        jogo (list): Lista de 15 números
    
    Returns:
        str: String formatada "01-02-03 | 06-07-08 | ..."
    """
    blocos = Config.BLOCOS_LOTOFACIL
    resultado = []
    
    for nome_bloco, numeros_bloco in blocos.items():
        dezenas_bloco = [f"{n:02d}" for n in jogo if n in numeros_bloco]
        resultado.append('-'.join(dezenas_bloco))
    
    return ' | '.join(resultado)