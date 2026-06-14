# Roteiro do vídeo pitch - até 4 minutos

## 0:00 a 0:25 - Abertura e problema
Olá, meu nome é [seu nome] e este é o projeto Estoque Fácil, uma aplicação desenvolvida em Python para controle de estoque. O problema trabalhado é comum em empresas que ainda controlam entrada e saída de produtos por planilhas, papéis ou anotações manuais, o que pode gerar falta de produtos, excesso de compras, erros de contagem e pouca rastreabilidade.

## 0:25 a 0:55 - Proposta da solução
A proposta do sistema é centralizar o cadastro de produtos, registrar entradas e saídas, mostrar o saldo atualizado e destacar itens abaixo da quantidade mínima. Com isso, a empresa ganha agilidade, reduz erros operacionais e consegue tomar decisões melhores sobre reposição de materiais.

## 0:55 a 1:30 - Tecnologias e segurança
A aplicação foi desenvolvida em Python utilizando Flask para a interface web e SQLite como banco de dados. O sistema possui login e sessão de usuário. Existem dois perfis: Administrador e Comum. O administrador pode cadastrar novos usuários, enquanto o usuário comum pode consultar produtos e registrar movimentações. As senhas são armazenadas com hash, o que evita guardar senha em texto puro no banco.

## 1:30 a 2:15 - Demonstração da navegação
Agora vou demonstrar o funcionamento. Na tela de login, acesso com o usuário administrador. Após entrar, o dashboard apresenta a quantidade de produtos cadastrados, o total de itens e os alertas de estoque mínimo. Na tela de produtos, é possível consultar os itens e visualizar em destaque os que precisam de reposição. Também posso cadastrar um novo produto informando nome, SKU, categoria, unidade, quantidade inicial, quantidade mínima e localização.

## 2:15 a 2:55 - Entrada, saída e validações
Na opção de movimentação, seleciono um produto, escolho se é entrada ou saída e informo a quantidade. O sistema valida os campos numéricos e não permite registrar saída maior do que o saldo disponível. Após salvar, o estoque é atualizado automaticamente e a movimentação fica registrada no histórico com data, produto, tipo de movimentação, quantidade, usuário responsável e motivo.

## 2:55 a 3:30 - Estrutura do código
A estrutura do projeto foi separada por responsabilidade. O arquivo app.py concentra as rotas da aplicação. O database.py cria a conexão e inicializa o banco. A pasta models contém as regras de usuário, produto e movimentação. A pasta templates possui as telas HTML e a pasta static contém o CSS. O arquivo schema.sql documenta a estrutura do banco, incluindo as tabelas users, products e stock_movements.

## 3:30 a 4:00 - Encerramento
Como resultado, o sistema melhora o processo de controle de estoque, mantém as informações mais seguras, aumenta a confiabilidade dos dados e oferece uma interface simples com alertas visuais. Futuramente, ele pode evoluir para relatórios em PDF, leitura por código de barras e integração com sistemas de venda. Obrigado pela atenção.
