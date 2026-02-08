"""
Configurações centralizadas da aplicação
"""

import os

class Config:
    """Classe de configuração do Flask"""
    
    # Configurações Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-lotofacil-secret-key-2025'
    
    # Configurações do Banco de Dados
    DATABASE_PATH = 'database.db'
    
    # API Caixa
    API_CAIXA_URL = 'https://servicebus2.caixa.gov.br/portaldeloterias/api/lotofacil'
    
    # Configurações de Geração de Jogos
    BLOCOS_LOTOFACIL = {
        'bloco_1': list(range(1, 6)),    # 01-05
        'bloco_2': list(range(6, 11)),   # 06-10
        'bloco_3': list(range(11, 16)),  # 11-15
        'bloco_4': list(range(16, 21)),  # 16-20
        'bloco_5': list(range(21, 26)),  # 21-25
    }
    
    DEZENAS_POR_BLOCO = 3  # Padrão 3-3-3-3-3