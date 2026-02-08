# 🍀 Sistema Lotofácil - Padrão 3-3-3-3-3

Sistema completo para geração e conferência de jogos da Lotofácil, utilizando arquitetura modular, interface web e integração com API oficial da Caixa.

## 🚀 Tecnologias

- **Python 3.10+**
- **Flask** (web framework)
- **SQLite** (banco de dados)
- **HTML/CSS/JavaScript** (interface)
- **API REST** (integração Caixa)

## 📦 Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/projetospyton2025/AnalisePorPosicao-Lotofacil.git
cd AnalisePorPosicao-Lotofacil
```

### 2. Crie um ambiente virtual (recomendado)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o ambiente (opcional)
```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite o .env com suas configurações
```

### 5. Execute o sistema
```bash
python app.py
```

### 6. Acesse no navegador
```
http://localhost:5053
```

## 🎯 Funcionalidades

### ✅ Geração de Jogos
- Padrão **3-3-3-3-3** (3 dezenas de cada bloco)
- Desdobramento matemático: C(5,3) = 10 combinações por bloco
- Total de **100.000 jogos possíveis**

### ✅ Integração com API Caixa
- Busca automática de resultados
- Atualização incremental
- Armazena dados completos para análises futuras

### ✅ Banco de Dados Completo
Armazena **todos** os campos da API:
- Dezenas em ordem de sorteio
- Dezenas em ordem crescente
- Valores e premiação
- Local do sorteio
- Rateio detalhado

### ✅ Interface Web
- Design com cores oficiais (#672666)
- Responsiva e moderna
- Fácil navegação

## 🧱 Arquitetura

```
/
├── app.py                      # Aplicação principal
├── config.py                   # Configurações
├── requirements.txt            # Dependências Python
├── .env.example                # Template de configuração
├── .gitignore                  # Arquivos ignorados pelo Git
├── database.db                 # Banco SQLite (gerado automaticamente)
├── models/
│   └── resultado_model.py      # Model completo
├── services/
│   ├── api_caixa_service.py    # Integração API
│   ├── desdobramento_service.py # Geração de jogos
│   └── lotofacil_service.py    # Lógica de negócio
├── routes/
│   ├── main_routes.py          # Rotas web
│   └── api_routes.py           # Rotas API
├── templates/
│   ├── base.html
│   ├── index.html
│   └── jogos.html
└── static/
    ├── css/style.css
    └── js/main.js
```

## 🎲 Como Funciona

### Divisão em Blocos
- **Bloco 1:** 01-05
- **Bloco 2:** 06-10
- **Bloco 3:** 11-15
- **Bloco 4:** 16-20
- **Bloco 5:** 21-25

### Padrão 3-3-3-3-3
Cada jogo contém exatamente:
- 3 dezenas do Bloco 1
- 3 dezenas do Bloco 2
- 3 dezenas do Bloco 3
- 3 dezenas do Bloco 4
- 3 dezenas do Bloco 5

**Total:** 15 dezenas por jogo

## 📊 API Endpoints

### `POST /api/atualizar`
Atualiza base de dados com todos os concursos da API Caixa

**Resposta:**
```json
{
  "total_concursos": 3461,
  "ja_existiam": 0,
  "novos_inseridos": 3461,
  "erros": 0,
  "total_final": 3461
}
```

### `GET /api/ultimo-resultado`
Retorna o último resultado disponível

### `GET /api/resultados`
Lista todos os resultados armazenados

### `GET /api/gerar-jogos?limite=10`
Gera jogos com padrão 3-3-3-3-3

**Parâmetros:**
- `limite` (opcional): Quantidade de jogos a retornar (padrão: 10)

### `POST /api/conferir`
Confere um jogo com resultado de um concurso

**Corpo da requisição:**
```json
{
  "jogo": [1, 2, 3, 6, 7, 8, 11, 12, 13, 16, 17, 18, 21, 22, 23],
  "concurso": 3461
}
```

## 🔧 Dependências

- **Flask 3.0.0** - Framework web
- **requests 2.31.0** - Cliente HTTP para API da Caixa
- **gunicorn 21.2.0** - Servidor WSGI para produção (opcional)
- **python-dotenv 1.0.0** - Gerenciamento de variáveis de ambiente

## 🚀 Deploy em Produção

### Usando Gunicorn (Linux/Mac)
```bash
gunicorn -w 4 -b 0.0.0.0:5053 app:create_app()
```

### Usando Waitress (Windows)
```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5053 app:create_app
```

## 🎨 Cores Oficiais

Baseado na identidade visual da Lotofácil:
- **Principal:** `#672666`
- **Escala completa:** 95% até 0% (22 variações)

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaAnalise`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova análise'`)
4. Push para a branch (`git push origin feature/NovaAnalise`)
5. Abra um Pull Request

## 📝 Licença

MIT License

## 👨‍💻 Autor

Sistema desenvolvido para análise e geração de jogos da Lotofácil

---

**Versão:** 1.0.0  
**Data:** Fevereiro 2026