from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

out = Path(__file__).resolve().parent / 'documentacao_estudo_caso.pdf'
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle', parent=styles['Title'], fontSize=22, leading=28, alignment=TA_CENTER, spaceAfter=18))
styles.add(ParagraphStyle(name='CoverSub', parent=styles['Normal'], fontSize=12, leading=16, alignment=TA_CENTER, spaceAfter=10))
styles.add(ParagraphStyle(name='H1x', parent=styles['Heading1'], fontSize=16, leading=20, spaceBefore=14, spaceAfter=8))
styles.add(ParagraphStyle(name='H2x', parent=styles['Heading2'], fontSize=13, leading=16, spaceBefore=10, spaceAfter=6))
styles.add(ParagraphStyle(name='Bodyx', parent=styles['BodyText'], fontSize=9.5, leading=13, alignment=TA_LEFT, spaceAfter=6))
styles.add(ParagraphStyle(name='Smallx', parent=styles['BodyText'], fontSize=8, leading=10, spaceAfter=4))
styles.add(ParagraphStyle(name='TableText', parent=styles['BodyText'], fontSize=7.8, leading=9.5))
styles.add(ParagraphStyle(name='HeaderCell', parent=styles['BodyText'], fontSize=7.8, leading=9.5, textColor=colors.white, fontName='Helvetica-Bold'))

story = []


def fix(text):
    repl = {
        'Estoque Facil': 'Estoque Fácil', 'Contextualizacao': 'Contextualização', 'contextualizacao': 'contextualização',
        'Aplicacao': 'Aplicação', 'aplicacao': 'aplicação', 'aplicacoes': 'aplicações',
        'Entregaveis': 'Entregáveis', 'entregaveis': 'entregáveis',
        'documentacao': 'documentação', 'Documentacao': 'Documentação',
        'movimentacao': 'movimentação', 'movimentacoes': 'movimentações', 'Movimentacao': 'Movimentação', 'Movimentacoes': 'Movimentações',
        'usuario': 'usuário', 'usuarios': 'usuários', 'Usuario': 'Usuário', 'Usuarios': 'Usuários',
        'sessao': 'sessão', 'Sessao': 'Sessão',
        'permissoes': 'permissões', 'funcoes': 'funções', 'Funcoes': 'Funções',
        'solucoes': 'soluções', 'Solucoes': 'Soluções',
        'referencia': 'referência', 'referencias': 'referências',
        'gestao': 'gestão', 'reposicao': 'reposição', 'decisao': 'decisão',
        'relatorios': 'relatórios', 'Relatorios': 'Relatórios',
        'papeis': 'papéis', 'principios': 'princípios',
        'saida': 'saída', 'saidas': 'saídas', 'Saida': 'Saída',
        'minimo': 'mínimo', 'minima': 'mínima', 'Minimo': 'Mínimo',
        'validacao': 'validação', 'Validacao': 'Validação', 'validacoes': 'validações', 'Validacoes': 'Validações',
        'numero': 'número', 'numeros': 'números', 'Numero': 'Número',
        'obrigatorios': 'obrigatórios', 'parametros': 'parâmetros',
        'informacoes': 'informações', 'disponivel': 'disponível', 'ate 4': 'até 4', 'ate': 'ate',
        'apos': 'após', 'Apos': 'Após', 'autenticacao': 'autenticação', 'Autenticacao': 'Autenticação',
        'rapido': 'rápido', 'rapida': 'rápida', 'facil': 'fácil', 'facilmente': 'facilmente',
        'navegavel': 'navegável', 'integracao': 'integração',
        'unico': 'único', 'unica': 'única', 'varias': 'várias',
        'Armazenar usuarios': 'Armazenar usuários',
        'auditar entradas e saidas': 'auditar entradas e saídas',
        'seguranca': 'segurança', 'Seguranca': 'Segurança',
        'producao': 'produção', 'padrao': 'padrão', 'politica': 'política', 'periodico': 'periódico',
        'visualizacao': 'visualização', 'Visualizacao': 'Visualização',
        'formularios': 'formulários', 'descricao': 'descrição', 'Descricao': 'Descrição',
        'Pros': 'Prós', 'contras': 'contras', 'implantacao': 'implantação', 'Implantacao': 'Implantação',
        'Operacao': 'Operação', 'historico': 'histórico', 'Historico': 'Histórico',
        'Mudanca': 'Mudança', 'conferencia': 'conferência',
        'Comecar': 'Começar', 'evolucao': 'evolução',
        'codigo': 'código', 'Consideracoes': 'Considerações',
        'solucao': 'solução', 'Solucao': 'Solução', 'reduzir': 'reduzir',
        'evoluir': 'evoluir', 'codigo de barras': 'código de barras',
        'video': 'vídeo',
        'demonstracao': 'demonstração', 'demonstrar': 'demonstrar',
        'atualizacao': 'atualização', 'atualizacoes': 'atualizações',
        'distribuir': 'distribuir', 'suficiente': 'suficiente',
        'Funcoes de geracao': 'Funções de geração', 'geracao': 'geração',
        'Credenciais': 'Credenciais', 'senha': 'senha',
        'nacional': 'nacional', 'armazem': 'armazém', 'avancadas': 'avançadas', 'avancado': 'avançado',
        'tres': 'três', 'decisao': 'decisão', 'academica': 'acadêmica',
        'controlar entradas, saidas': 'controlar entradas, saídas',
        'saida maior': 'saída maior', 'saida e': 'saída e',
        'saída maior': 'saída maior',
    }
    for a, b in repl.items():
        text = text.replace(a, b)
    return text

def p(text, style='Bodyx'):
    story.append(Paragraph(fix(text), styles[style]))

def h1(text):
    story.append(Paragraph(fix(text), styles['H1x']))

def h2(text):
    story.append(Paragraph(fix(text), styles['H2x']))

def cell(text, header=False):
    return Paragraph(fix(str(text)), styles['HeaderCell' if header else 'TableText'])

def table(rows, widths=None, font_size=8):
    data = [[cell(c, header=(i == 0)) for c in row] for i, row in enumerate(rows)]
    tbl = Table(data, colWidths=widths, hAlign='LEFT', repeatRows=1)
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1f2937')),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.35, colors.HexColor('#cbd5e1')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 8))

def arrow(d, x1, y1, x2, y2):
    d.add(Line(x1, y1, x2, y2, strokeColor=colors.HexColor('#334155'), strokeWidth=1.2))
    if x1 == x2:
        pts = [x2, y2, x2-4, y2+8, x2+4, y2+8] if y2 < y1 else [x2, y2, x2-4, y2-8, x2+4, y2-8]
    else:
        pts = [x2, y2, x2-8, y2+4, x2-8, y2-4] if x2 > x1 else [x2, y2, x2+8, y2+4, x2+8, y2-4]
    d.add(Polygon(pts, fillColor=colors.HexColor('#334155'), strokeColor=colors.HexColor('#334155')))

def box(d, x, y, w, h, text, fill='#e0f2fe'):
    d.add(Rect(x, y, w, h, rx=8, ry=8, fillColor=colors.HexColor(fill), strokeColor=colors.HexColor('#334155'), strokeWidth=1))
    lines = fix(text).split('\n')
    for i, line in enumerate(lines):
        d.add(String(x+w/2, y+h/2+5-(i*11), line, textAnchor='middle', fontName='Helvetica-Bold' if i == 0 else 'Helvetica', fontSize=8, fillColor=colors.HexColor('#0f172a')))

story.append(Spacer(1, 4*cm))
p('Estudo de Caso', 'CoverTitle')
p('Sistema de Controle de Estoque - Estoque Facil', 'CoverTitle')
p('Disciplina: Development with Python', 'CoverSub')
p('Aplicacao Python com Flask, SQLite, login, perfis de usuario, alertas e movimentacao de estoque.', 'CoverSub')
story.append(Spacer(1, 2*cm))
p('Entregaveis contemplados: documentacao e modelagem, projeto pratico e roteiro de video pitch.', 'CoverSub')
story.append(PageBreak())

h1('1. Contextualizacao do problema')
p('O controle de estoque e essencial para empresas que precisam acompanhar entradas, saidas, saldo disponivel e necessidade de reposicao. Quando esse processo e feito manualmente, surgem riscos como erro de contagem, perda de rastreabilidade, falta de produtos, compras desnecessarias e dificuldade para consultar informacoes em tempo real.')
p('O projeto Estoque Facil foi desenvolvido para simular um sistema empresarial simples, mas completo, capaz de cadastrar produtos, controlar movimentacoes, exibir alertas de estoque minimo, proteger o acesso por login e separar permissoes entre administrador e usuario comum.')

h1('2. Pesquisa de solucoes existentes')
p('Como referencia de mercado, foram observadas solucoes como Odoo Inventory, Zoho Inventory e ERP Olist/Tiny. O Odoo apresenta recursos de gestao de armazem, reposicao e rotas avancadas. O Zoho Inventory destaca rastreamento de estoque, alertas de baixo estoque, relatorios e papeis de usuario. O ERP Olist/Tiny e um exemplo nacional de sistema integrado para estoque, pedidos, notas fiscais e gestao empresarial.')
p('Essas referencias mostram que um sistema de estoque precisa ter tres pilares: dados confiaveis, atualizacao rapida do saldo e apoio a decisao por alertas e relatorios. A aplicacao proposta usa uma escala academica, mas preserva esses principios.')

h1('3. Objetivo da aplicacao')
p('Desenvolver uma aplicacao em Python para controlar a entrada e saida de produtos e materiais, com interface de navegacao, banco de dados, autenticacao, perfis de acesso e alerta visual para produtos abaixo ou no limite minimo definido.')

h1('4. Funcionalidades implementadas')
table([
    ['Funcionalidade', 'Descricao'],
    ['Login e sessao', 'Usuario informa login e senha. Apos autenticacao, a sessao identifica nome e perfil.'],
    ['Perfis de acesso', 'Administrador pode cadastrar usuarios. Usuario comum pode consultar produtos e registrar movimentacoes.'],
    ['Cadastro de produto', 'Campos obrigatorios e validacao de numeros para quantidade inicial e estoque minimo.'],
    ['Entrada e saida', 'Movimentacoes atualizam automaticamente o saldo do produto.'],
    ['Validacao de saldo', 'O sistema bloqueia saida maior que a quantidade disponivel.'],
    ['Alertas visuais', 'Produtos com quantidade menor ou igual ao minimo sao destacados.'],
    ['Historico', 'Cada movimentacao registra data, produto, tipo, quantidade, usuario e motivo.'],
    ['Banco SQLite', 'Dados persistidos em tabelas relacionais: users, products e stock_movements.'],
    ['Senha com hash', 'As senhas sao armazenadas por hash, evitando texto puro no banco.'],
], widths=[4.2*cm, 11.8*cm])

h1('5. Tecnologias e justificativas')
table([
    ['Tecnologia', 'Uso no projeto', 'Justificativa'],
    ['Python', 'Linguagem principal', 'Sintaxe simples, adequada para aprendizagem e desenvolvimento rapido.'],
    ['Flask', 'Interface web e rotas', 'Framework leve para criar telas, formularios e integracao com o back-end.'],
    ['SQLite', 'Banco de dados', 'Banco local, simples de distribuir no ZIP e suficiente para o estudo de caso.'],
    ['HTML/CSS', 'Templates e layout', 'Interface navegavel, responsiva e facil de demonstrar no video.'],
    ['Werkzeug Security', 'Hash de senha', 'Funcoes de geracao e validacao de hash para autenticacao.'],
], widths=[3.0*cm, 4.2*cm, 8.8*cm])

h1('6. Modelagem de dados')
p('A modelagem foi construida com tres entidades principais: usuarios, produtos e movimentacoes. Um usuario pode registrar varias movimentacoes; um produto pode ter varias movimentacoes; cada movimentacao pertence a um unico produto e a um unico usuario.')
table([
    ['Tabela', 'Campos principais', 'Responsabilidade'],
    ['users', 'id, name, username, password_hash, role, active, created_at', 'Armazenar usuarios, credenciais protegidas e perfil de acesso.'],
    ['products', 'id, name, sku, category, unit, quantity, min_quantity, location', 'Controlar cadastro, saldo atual e parametros de alerta.'],
    ['stock_movements', 'id, product_id, user_id, movement_type, quantity, reason, created_at', 'Auditar entradas e saidas realizadas no estoque.'],
], widths=[3.2*cm, 6.6*cm, 6.2*cm])

h2('Modelo relacional simplificado')
d = Drawing(450, 190)
box(d, 20, 115, 125, 58, 'users\n1 usuario', '#dbeafe')
box(d, 165, 35, 135, 58, 'stock_movements\nN movimentacoes', '#fef3c7')
box(d, 325, 115, 125, 58, 'products\n1 produto', '#dcfce7')
arrow(d, 145, 130, 165, 80)
arrow(d, 325, 130, 300, 80)
d.add(String(65, 105, 'users.id -> user_id', fontSize=7, textAnchor='middle'))
d.add(String(382, 105, 'products.id -> product_id', fontSize=7, textAnchor='middle'))
story.append(d)
story.append(Spacer(1, 8))

h1('7. Fluxograma da aplicacao')
p('O fluxo principal parte do login. Apos autenticacao, o usuario acessa o dashboard e navega pelas funcoes permitidas ao seu perfil. As movimentacoes validam dados e atualizam o estoque de forma transacional.')
d2 = Drawing(460, 300)
box(d2, 175, 255, 110, 35, 'Inicio', '#e0f2fe')
box(d2, 160, 205, 140, 36, 'Login\nusuario/senha', '#dbeafe')
box(d2, 160, 155, 140, 36, 'Validar sessao\ne perfil', '#fef3c7')
box(d2, 20, 90, 120, 38, 'Produtos\ncadastrar/editar', '#dcfce7')
box(d2, 170, 90, 120, 38, 'Movimentacao\nentrada/saida', '#dcfce7')
box(d2, 320, 90, 120, 38, 'Usuarios\nadmin', '#fee4e2')
box(d2, 170, 35, 120, 38, 'Atualizar saldo\ne historico', '#e0f2fe')
box(d2, 170, 0, 120, 25, 'Relatorios e alertas', '#dbeafe')
arrow(d2, 230, 255, 230, 241)
arrow(d2, 230, 205, 230, 191)
arrow(d2, 230, 155, 80, 128)
arrow(d2, 230, 155, 230, 128)
arrow(d2, 230, 155, 380, 128)
arrow(d2, 230, 90, 230, 73)
arrow(d2, 230, 35, 230, 25)
story.append(d2)
story.append(Spacer(1, 8))

h1('8. Regras de negocio e validacoes')
table([
    ['Regra', 'Como foi atendida'],
    ['Campos obrigatorios', 'Produto exige nome, quantidade inicial e quantidade minima; usuario exige nome, login, senha e perfil.'],
    ['Numero no lugar correto', 'Campos de quantidade usam input number e validacao no back-end com conversao para inteiro.'],
    ['Estoque nao negativo', 'Saida maior que o saldo e bloqueada antes da atualizacao.'],
    ['Acesso por perfil', 'Rotas de usuarios sao protegidas por decorator admin_required.'],
    ['Rastreabilidade', 'Toda movimentacao registra usuario, data, produto, tipo, quantidade e motivo.'],
    ['Alerta de reposicao', 'Produto com quantity <= min_quantity fica em destaque no dashboard, produtos e relatorios.'],
], widths=[4.2*cm, 11.8*cm])

h1('9. Seguranca da informacao')
p('O sistema utiliza autenticacao por login e senha, sessao de usuario e controle de perfil. O cadastro de novos usuarios e restrito ao administrador. As senhas nao sao gravadas em texto puro; sao armazenadas como hash. Essa decisao reduz o impacto caso o banco seja acessado indevidamente.')
p('Para um ambiente de producao, recomenda-se trocar a SECRET_KEY padrao, usar HTTPS, criar politica de senha mais forte, registrar logs de auditoria e fazer backup periodico do banco.')

h1('10. Usabilidade e visualizacao')
p('A interface possui menu superior, formularios simples, campos com descricao clara, mensagens de sucesso/erro e destaque em vermelho claro para produtos abaixo ou no limite de estoque minimo. O objetivo e permitir que o operador execute tarefas comuns com poucos cliques.')

h1('11. Pros, contras e barreiras de implantacao')
table([
    ['Aspecto', 'Ponto positivo', 'Desafio/risco', 'Mitigacao proposta'],
    ['Operacao', 'Saldo atualizado e historico consultavel.', 'Erros no cadastro inicial.', 'Treinamento e conferencia dos dados antes de liberar o uso.'],
    ['Gestao', 'Alertas ajudam a evitar falta de produtos.', 'Mudanca cultural dos colaboradores.', 'Implantacao gradual e demonstracao dos ganhos.'],
    ['Financeiro', 'Reduz compra emergencial e excesso de estoque.', 'Investimento inicial em implantacao.', 'Comecar com solucao simples e evoluir por etapas.'],
    ['Seguranca', 'Acesso controlado por usuario e perfil.', 'Senhas fracas ou compartilhadas.', 'Politica de senha e orientacao aos usuarios.'],
], widths=[2.4*cm, 4.7*cm, 4.3*cm, 4.6*cm])

h1('12. Estrutura do projeto')
code_tree = '''projeto_controle_estoque/
|-- app.py
|-- database.py
|-- schema.sql
|-- requirements.txt
|-- data/estoque.db
|-- models/
|   |-- user_model.py
|   |-- product_model.py
|   |-- movement_model.py
|-- utils/auth.py
|-- templates/
|   |-- base.html, login.html, dashboard.html, products.html
|   |-- product_form.html, movement_form.html, movements.html
|   |-- reports.html, users.html, user_form.html
|-- static/css/styles.css
|-- docs/documentacao_estudo_caso.pdf
|-- docs/roteiro_pitch.md'''
story.append(Preformatted(code_tree, styles['Smallx']))
story.append(Spacer(1, 8))

h1('13. Consideracoes finais')
p('O projeto atende ao desafio de criar uma aplicacao de controle de estoque com interface, banco de dados, validacoes, perfis, sessao de usuario, criptografia de senha e alertas. A solucao melhora o processo ao reduzir controles manuais, aumenta a confiabilidade por registrar movimentacoes e oferece base para evolucao futura, como exportacao de relatorios, leitor de codigo de barras, controle por lote/validade e integracao com vendas.')

h1('14. Roteiro resumido do video pitch')
p('O roteiro completo esta no arquivo docs/roteiro_pitch.md. A estrutura sugerida para ate 4 minutos e: abertura do problema, proposta da solucao, tecnologias e seguranca, demonstracao da navegacao, registro de entrada/saida, estrutura do codigo e encerramento com beneficios.')

h1('15. Referencias consultadas')
for r in [
    'Python Software Foundation. Python 3 - documentacao oficial.',
    'Flask. Documentacao oficial do Flask 3.1.',
    'Werkzeug. Documentacao das funcoes generate_password_hash e check_password_hash.',
    'Python. sqlite3 - DB-API 2.0 interface for SQLite databases.',
    'OWASP. Password Storage Cheat Sheet.',
    'Odoo. Odoo Inventory documentation.',
    'Zoho. Zoho Inventory features.',
    'Olist/Tiny. Controle de estoque automatizado e integrado ao ERP.',
]:
    p('- ' + r, 'Smallx')


def add_page_num(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(colors.HexColor('#64748b'))
    canvas.drawRightString(A4[0] - 1.5*cm, 1*cm, f'Pagina {doc.page}')
    canvas.restoreState()

pdf = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=1.6*cm, leftMargin=1.6*cm, topMargin=1.5*cm, bottomMargin=1.5*cm)
pdf.build(story, onFirstPage=add_page_num, onLaterPages=add_page_num)
print(out)
