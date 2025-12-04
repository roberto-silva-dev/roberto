# Projeto Final - Sistema de Controle de Gastos

## Descrição

Desenvolver um sistema de controle de gastos usando **Django**,
**ModelForm**, **views function-based**, **Django Filters**, **Models**
e **templates com herança**.\
O sistema deve permitir registrar despesas e receitas, categorizá-las,
listar, filtrar, editar e excluir, além de exibir um resumo financeiro.

------------------------------------------------------------------------

## Requisitos

### 1. Autenticação

-   Login e logout.
-   Cada usuário visualiza apenas suas próprias movimentações.

### 2. Modelos

#### Categoria

-   `nome` (CharField)
-   `tipo` (CharField com `choices`: "despesa" ou "receita")
-   `usuario` (ForeignKey - Chave estrangeira para o model User)

#### Movimentacao

-   `valor` (Decimal)
-   `descricao` (CharField)
-   `data` (DateField)
-   `categoria` (ForeignKey - Chave estrangeira para o model Categoria)
-   `usuario` (ForeignKey - Chave estrangeira para o model User)

------------------------------------------------------------------------

## Funcionalidades

### CRUD Completo

-   Categorias
-   Movimentações (ModelForm obrigatório)

### Listagem e Filtros

-   Utilizar **django-filter** para:
    -   nome
    -   tipo
    -   categoria
    -   descricao
    -   valor
    -   data (intervalo)

### Resumo Financeiro

-   Total receitas
-   Total despesas
-   Saldo atual\
    (Cálculo feito na view e exibido no template)

### Regras de Desenvolvimento

-   Views baseadas em função (**FBVs**)
-   ModelForms (arquivo `forms.py` com os campos para o formulário)
-   Templates com herança (`base.html`)
-   Utilizar bootstrap (CDN)

------------------------------------------------------------------------

## Extras Opcionais

-   Exportação para CSV
-   Paginação
-   Dashboard simples com cards

------------------------------------------------------------------------

## Entrega

-   Repositório público no GitHub
-   Apresentação curta em dia de aula (1--3 min) mostrando funcionalidades
-   Arquivo README.md explicando execução do projeto