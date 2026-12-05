# Sistema de Cadastro

Sistema de cadastro desenvolvido com Python e Flask, com funcionalidades de gerenciamento de funcionários e outras operações.

## Sobre o projeto

Este projeto foi desenvolvido como forma de praticar meus conhecimentos em Python, Flask, banco de dados e organização de aplicações web.

## O que aprendi durante o desenvolvimento

### 1. Estrutura de projetos Flask

Aprendi a organizar melhor a aplicação, separando os arquivos em pastas e utilizando `__init__.py`, evitando concentrar toda a lógica em um único arquivo, como `main.py` ou `app.py`.

### 2. Consultas ao banco de dados

Aprendi a realizar consultas utilizando SQLAlchemy e o método `filter_by()`.

Exemplo:

```python
funcionario = Funcionario.query.filter_by(email=email).first()
```

### 3. Herança de templates com Jinja2

Aprendi a utilizar `extends` e `block` para reutilizar estruturas HTML e atualizar somente partes específicas da página.

Exemplo:

```html
{% extends "base.html" %}

{% block produtos %}
{% endblock %}

{% block clientes %}
{% endblock %}
```

### 4. Validação de múltiplos formulários

Aprendi a identificar qual formulário foi enviado utilizando `request.form`, principalmente quando existem vários botões de submit na mesma página.

Exemplo:

```python
if form_cadastro_produto.validate_on_submit() and 'botao_submit_produto' in request.form:
```

### 5. Validação de login

Aprendi a comparar os dados enviados pelo formulário com os dados encontrados no banco de dados.

Exemplo:

```python
if funcionario.email == form_login_funcionario.email.data:
    # Validação do usuário
```
