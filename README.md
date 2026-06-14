# Estoque Fácil - Sistema de Controle de Estoque

Aplicação desenvolvida em Python com Flask e SQLite para controlar cadastro de produtos, entradas e saídas de materiais, alertas de estoque mínimo, login, sessão de usuário e perfis de acesso.

## Funcionalidades

- Login com sessão de usuário.
- Perfis: Administrador e Comum.
- Criptografia de senha com hash do Werkzeug.
- Cadastro e edição de produtos/materiais.
- Registro de entrada e saída de estoque.
- Validação de campos numéricos e obrigatórios.
- Bloqueio de saída maior que o saldo disponível.
- Listagem de produtos com alerta visual para estoque mínimo.
- Histórico de movimentações com usuário responsável.
- Cadastro de usuários restrito ao administrador.
- Banco SQLite e script SQL inclusos.

## Tecnologias

- Python 3
- Flask
- SQLite
- HTML/CSS
- Werkzeug Security

## Como executar

1. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Inicialize o banco, se necessário:

```bash
python database.py
```

4. Execute a aplicação:

```bash
python app.py
```

5. Acesse no navegador:

```text
http://127.0.0.1:5000
```

## Usuários de demonstração

- Administrador: `admin` / `admin123`
- Usuário comum: `operador` / `operador123`

## Estrutura do projeto

```text
projeto_controle_estoque/
├── app.py
├── database.py
├── schema.sql
├── requirements.txt
├── data/
│   └── estoque.db
├── models/
│   ├── user_model.py
│   ├── product_model.py
│   └── movement_model.py
├── utils/
│   └── auth.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── products.html
│   ├── product_form.html
│   ├── movement_form.html
│   ├── movements.html
│   ├── reports.html
│   ├── users.html
│   └── user_form.html
└── static/
    └── css/styles.css
```