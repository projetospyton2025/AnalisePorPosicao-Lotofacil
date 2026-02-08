"""
Model para armazenamento completo dos resultados da Lotofácil
Inclui TODOS os campos da API para análises futuras
"""

import sqlite3
import json
from config import Config

def get_connection():
    """Retorna conexão com o banco de dados"""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def criar_tabela():
    """
    Cria tabela completa com todos os campos da API Caixa
    Armazena dezenas em ordem de sorteio E ordem crescente
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resultados (
            numero INTEGER PRIMARY KEY,
            data_apuracao TEXT NOT NULL,
            acumulado INTEGER NOT NULL,
            data_proximo_concurso TEXT,
            
            -- DEZENAS (ambas as ordenações)
            dezenas_sorteadas_ordem_sorteio TEXT NOT NULL,
            lista_dezenas TEXT NOT NULL,
            
            -- VALORES E PRÊMIOS
            valor_arrecadado REAL,
            valor_acumulado_proximo_concurso REAL,
            valor_estimado_proximo_concurso REAL,
            valor_acumulado_concurso_especial REAL,
            valor_total_premio_faixa_um REAL,
            
            -- LOCAL DO SORTEIO
            local_sorteio TEXT,
            nome_municipio_uf_sorteio TEXT,
            
            -- PREMIAÇÃO DETALHADA
            lista_rateio_premio TEXT,
            
            -- METADADOS
            observacao TEXT,
            ultimo_concurso INTEGER,
            indicador_concurso_especial INTEGER,
            tipo_publicacao INTEGER,
            
            -- CONTROLE
            data_insercao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Criar índices para otimizar consultas futuras
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_data_apuracao ON resultados(data_apuracao)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_ultimo_concurso ON resultados(ultimo_concurso)')
    
    conn.commit()
    conn.close()
    print("✅ Tabela 'resultados' criada/verificada com sucesso")

def salvar_resultado(dados_api):
    """
    Salva resultado completo da API no banco
    Evita duplicação por número do concurso
    
    Args:
        dados_api (dict): Dados completos retornados pela API
    
    Returns:
        bool: True se salvou, False se já existia
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Verificar se já existe
    cursor.execute('SELECT numero FROM resultados WHERE numero = ?', (dados_api['numero'],))
    if cursor.fetchone():
        conn.close()
        return False
    
    # Preparar dados
    dezenas_ordem_sorteio = json.dumps(dados_api.get('dezenasSorteadasOrdemSorteio', []))
    lista_dezenas = json.dumps(dados_api.get('listaDezenas', []))
    lista_rateio = json.dumps(dados_api.get('listaRateioPremio', []))
    
    # Inserir
    cursor.execute('''
        INSERT INTO resultados (
            numero, data_apuracao, acumulado, data_proximo_concurso,
            dezenas_sorteadas_ordem_sorteio, lista_dezenas,
            valor_arrecadado, valor_acumulado_proximo_concurso,
            valor_estimado_proximo_concurso, valor_acumulado_concurso_especial,
            valor_total_premio_faixa_um, local_sorteio, nome_municipio_uf_sorteio,
            lista_rateio_premio, observacao, ultimo_concurso,
            indicador_concurso_especial, tipo_publicacao
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        dados_api['numero'],
        dados_api.get('dataApuracao'),
        1 if dados_api.get('acumulado') else 0,
        dados_api.get('dataProximoConcurso'),
        dezenas_ordem_sorteio,
        lista_dezenas,
        dados_api.get('valorArrecadado'),
        dados_api.get('valorAcumuladoProximoConcurso'),
        dados_api.get('valorEstimadoProximoConcurso'),
        dados_api.get('valorAcumuladoConcursoEspecial'),
        dados_api.get('valorTotalPremioFaixaUm'),
        dados_api.get('localSorteio'),
        dados_api.get('nomeMunicipioUFSorteio'),
        lista_rateio,
        dados_api.get('observacao'),
        1 if dados_api.get('ultimoConcurso') else 0,
        dados_api.get('indicadorConcursoEspecial'),
        dados_api.get('tipoPublicacao')
    ))
    
    conn.commit()
    conn.close()
    return True

def buscar_todos_resultados():
    """
    Busca todos os resultados ordenados por concurso (decrescente)
    
    Returns:
        list: Lista de dicionários com todos os resultados
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            numero, data_apuracao, acumulado,
            dezenas_sorteadas_ordem_sorteio, lista_dezenas,
            valor_arrecadado, valor_acumulado_proximo_concurso,
            local_sorteio, nome_municipio_uf_sorteio,
            lista_rateio_premio
        FROM resultados
        ORDER BY numero DESC
    ''')
    
    resultados = []
    for row in cursor.fetchall():
        resultados.append({
            'numero': row['numero'],
            'data_apuracao': row['data_apuracao'],
            'acumulado': bool(row['acumulado']),
            'dezenas_ordem_sorteio': json.loads(row['dezenas_sorteadas_ordem_sorteio']),
            'dezenas_crescente': json.loads(row['lista_dezenas']),
            'valor_arrecadado': row['valor_arrecadado'],
            'valor_acumulado': row['valor_acumulado_proximo_concurso'],
            'local_sorteio': row['local_sorteio'],
            'municipio_uf': row['nome_municipio_uf_sorteio'],
            'rateio': json.loads(row['lista_rateio_premio']) if row['lista_rateio_premio'] else []
        })
    
    conn.close()
    return resultados

def buscar_resultado_por_numero(numero):
    """Busca resultado específico por número do concurso"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM resultados WHERE numero = ?', (numero,))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
    
    return dict(row)

def contar_resultados():
    """Retorna quantidade total de resultados no banco"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) as total FROM resultados')
    total = cursor.fetchone()['total']
    conn.close()
    return total