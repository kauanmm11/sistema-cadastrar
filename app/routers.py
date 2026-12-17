from flask import render_template, url_for, redirect, flash, request
from app.form import ProdutoForm, ClienteForm, UsuarioForm, FormLoginUsuario
from app.models import Produto, Cliente, Usuario
from flask_login import login_required, login_user, logout_user, current_user
from app import app, db, bcrypt

@app.route('/', methods=['GET', 'POST'])
def home():
    form_cadastro_usuario = UsuarioForm()
    form_login_usuario = FormLoginUsuario()

    # CADASTRO DE USUÁRIO
    if (form_cadastro_usuario.validate_on_submit() and 'botao_submit_cadastrar_usuario' in request.form):
        senha_hash = bcrypt.generate_password_hash(
            form_cadastro_usuario.senha.data
        ).decode('utf-8')

        usuario = Usuario(
            nome=form_cadastro_usuario.nome.data,
            email=form_cadastro_usuario.email.data,
            senha=senha_hash,
            tipo=form_cadastro_usuario.tipo.data
        )

        db.session.add(usuario)
        db.session.commit()

        flash(f'Cadastro realizado com sucesso! E-mail: {usuario.email}','alert-success')

        return redirect(url_for('home'))

    # LOGIN DE USUÁRIO
    if (form_login_usuario.validate_on_submit() and 'botao_submit_login_usuario' in request.form):
        usuario = Usuario.query.filter_by(
            email=form_login_usuario.email.data
        ).first()

        if usuario and bcrypt.check_password_hash(usuario.senha,form_login_usuario.senha.data):
            login_user(usuario)

            flash('Login realizado com sucesso!', 'alert-success')
            return redirect(url_for('home'))

        flash('Erro: e-mail ou senha incorretos.', 'alert-danger')
        return redirect(url_for('home'))

    usuarios = Usuario.query.all()

    return render_template(
        'home.html', form_cadastro_usuario=form_cadastro_usuario, form_login_usuario=form_login_usuario,usuarios=usuarios, current_user=current_user)


@app.route('/cadastrar', methods=['GET', 'POST'])
@login_required
def form_cadastrar():
    form_cadastro_produto = ProdutoForm()
    form_cadastro_cliente = ClienteForm()

    if form_cadastro_produto.validate_on_submit() and 'btn_submit_produto' in request.form:
        produto = Produto(
            nome=form_cadastro_produto.nome.data,
            descricao=form_cadastro_produto.descricao.data,
            preco_compra=form_cadastro_produto.preco_compra.data,
            preco_venda=form_cadastro_produto.preco_venda.data,
            codigo=form_cadastro_produto.codigo.data,
            )
        db.session.add(produto)
        db.session.commit()
        flash('Confirmado Cadastro do Produto', 'alert-success')
        return redirect(url_for('produtos'))
    if form_cadastro_cliente.validate_on_submit() and 'btn_submit_cliente' in request.form:
        cliente = Cliente(
            nome_cliente=form_cadastro_cliente.nome.data,
            email=form_cadastro_cliente.email.data,
            cpf_cnpj=form_cadastro_cliente.cpf_cnpj.data,
            telefone=form_cadastro_cliente.telefone.data,
        )
        db.session.add(cliente)
        db.session.commit()
        flash('Confirmado Cadastro do Cliente', 'alert-success')
        return redirect(url_for('clientes'))

    return render_template('form.html', form_cadastro_produto=form_cadastro_produto, form_cadastro_cliente=form_cadastro_cliente)


@app.route('/cadastrados/produtos', methods=['GET', 'POST'])
@login_required
def produtos():
    form_cadastro_produto = ProdutoForm()
    form_cadastro_cliente = ClienteForm()
    produtos = Produto.query.all()
    return render_template('produtos.html', produtos=produtos, form_cadastro_produto=form_cadastro_produto, form_cadastro_cliente=form_cadastro_cliente)


@app.route('/cadastrados/clientes', methods=['GET', 'POST'])
@login_required
def clientes():
    form_cadastro_cliente = ClienteForm()
    form_cadastro_produto = ProdutoForm()
    clientes = Cliente.query.all()
    return render_template('clientes.html', clientes=clientes, form_cadastro_cliente=form_cadastro_cliente, form_cadastro_produto=form_cadastro_produto)

@app.route('/sair')
def sair():
    logout_user()
    flash('Saiu do seu perfil com sucesso', 'alert-success')
    return redirect(url_for('home'))