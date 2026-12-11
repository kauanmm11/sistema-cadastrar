from flask import render_template, url_for, redirect, flash, request
from app.form import FormCadastroProduto, FormCadastroCliente, FormCadastroFuncionario, FormLoginfuncionario
from app.models import Produto, Cliente, Funcionario
from flask_login import login_required, login_user, logout_user, current_user
from app import app, db, bcrypt

@app.route('/', methods=['GET', 'POST'])
def home():
    form_cadastro_funcionario = FormCadastroFuncionario()
    form_login_funcionario = FormLoginfuncionario()
    if form_cadastro_funcionario.validate_on_submit() and 'botao_submit_cadastrar_funcionario' in request.form:
        senha_hash = bcrypt.generate_password_hash(form_cadastro_funcionario.senha.data)
        funcionario = Funcionario(
            nome_funcionario=form_cadastro_funcionario.nome_funcionario.data,
            email=form_cadastro_funcionario.email.data,
            senha=senha_hash
        )
        db.session.add(funcionario)
        db.session.commit()
        flash(f'Confirmado Cadastro feito com sucesso no E-mail {funcionario.email}', 'alert-success')
        return redirect(url_for('home'))
    
    if form_login_funcionario.validate_on_submit() and 'botao_submit_login_funcionario' in request.form:
        funcionario = Funcionario.query.filter_by(email=form_login_funcionario.email.data).first()
        if funcionario and bcrypt.check_password_hash(funcionario.senha,form_login_funcionario.senha.data):
            login_user(funcionario)
            flash(f'Confirmado Cadastro feito com sucesso no E-mail {form_login_funcionario.email.data}', 'alert-success')
            return redirect(url_for('home'))
        else:
            flash(f'Erro, E-mail ou senha incorretos.', 'alert-danger')
            return redirect(url_for('home'))

    funcionario = Funcionario.query.all()
    return render_template('home.html', form_cadastro_funcionario=form_cadastro_funcionario, form_login_funcionario=form_login_funcionario, funcionario=funcionario, current_user=current_user)


@app.route('/cadastrar', methods=['GET', 'POST'])
@login_required
def form_cadastrar():
    form_cadastro_produto = FormCadastroProduto()
    form_cadastro_cliente = FormCadastroCliente()

    if form_cadastro_produto.validate_on_submit() and 'botao_submit_produto' in request.form:
        produto = Produto(
            nome_produto=form_cadastro_produto.nome_produto.data,
            categoria=form_cadastro_produto.categoria.data,
            preco=form_cadastro_produto.preco.data,
            qtd_produto=form_cadastro_produto.qtd_produto.data
            )
        db.session.add(produto)
        db.session.commit()
        flash('Confirmado Cadastro do Produto', 'alert-success')
        return redirect(url_for('produtos'))
    if form_cadastro_cliente.validate_on_submit() and 'botao_submit_cliente' in request.form:
        cliente = Cliente(
            nome_cliente=form_cadastro_cliente.nome_cliente.data,
            email=form_cadastro_cliente.email.data,
            cidade=form_cadastro_cliente.cidade.data,
            estado=form_cadastro_cliente.estado.data,
            cpf=form_cadastro_cliente.cpf.data
        )
        db.session.add(cliente)
        db.session.commit()
        flash('Confirmado Cadastro do Cliente', 'alert-success')
        return redirect(url_for('clientes'))

    return render_template('form.html', form_cadastro_produto=form_cadastro_produto, form_cadastro_cliente=form_cadastro_cliente)


@app.route('/cadastrados/produtos', methods=['GET', 'POST'])
@login_required
def produtos():
    form_cadastro_produto = FormCadastroProduto()
    form_cadastro_cliente = FormCadastroCliente()
    produtos = Produto.query.all()
    return render_template('produtos.html', produtos=produtos, form_cadastro_produto=form_cadastro_produto, form_cadastro_cliente=form_cadastro_cliente)


@app.route('/cadastrados/clientes', methods=['GET', 'POST'])
@login_required
def clientes():
    form_cadastro_cliente = FormCadastroCliente()
    form_cadastro_produto = FormCadastroProduto()
    clientes = Cliente.query.all()
    return render_template('clientes.html', clientes=clientes, form_cadastro_cliente=form_cadastro_cliente, form_cadastro_produto=form_cadastro_produto)

@app.route('/sair')
def sair():
    logout_user()
    flash('Saiu do seu perfil com sucesso', 'alert-success')
    return redirect(url_for('home'))