from flask import render_template, url_for, redirect, flash, request, session
from app.form import ProdutoForm, ClienteForm, UsuarioForm, FormLoginUsuario, EmpresaForm
from app.models import Produto, Cliente, Usuario, Empresa
from flask_login import login_required, login_user, logout_user, current_user
from app import app, db, bcrypt


@app.route('/', methods=['GET', 'POST'])
def home():

    form_cadastro_empresa = EmpresaForm()
    form_cadastro_usuario = UsuarioForm()
    form_login_usuario = FormLoginUsuario()

    # ETAPA 1 - CADASTRO DA EMPRESA
    if 'btn_submit_empresa' in request.form and form_cadastro_empresa.validate_on_submit():

        empresa = Empresa(
            nome=form_cadastro_empresa.nome.data,
            cnpj=form_cadastro_empresa.cnpj.data,
            email=form_cadastro_empresa.email.data,
            telefone=form_cadastro_empresa.telefone.data
        )

        db.session.add(empresa)
        db.session.commit()

        session['empresa_cadastro_id'] = empresa.id
        session['cadastro_etapa'] = 'admin'

        flash('Empresa cadastrada! Agora cadastre o administrador.', 'alert-success')

        return redirect(url_for('home'))

    # ETAPA 2 - CADASTRO DO ADMINISTRADOR
    if 'botao_submit_cadastrar_usuario' in request.form:

        # O primeiro usuário sempre será administrador
        form_cadastro_usuario.tipo.data = 'admin'

        if form_cadastro_usuario.validate_on_submit():

            empresa_id = session.get('empresa_cadastro_id')

            if not empresa_id:
                flash('Cadastre uma empresa primeiro.', 'alert-danger')
                return redirect(url_for('home'))

            empresa = db.session.get(Empresa, empresa_id)

            if not empresa or empresa.usuarios:
                session.pop('empresa_cadastro_id', None)
                session.pop('cadastro_etapa', None)

                flash('Não foi possível concluir o cadastro.', 'alert-danger')
                return redirect(url_for('home'))

            senha_hash = bcrypt.generate_password_hash(
                form_cadastro_usuario.senha.data
            ).decode('utf-8')

            usuario = Usuario(
                nome=form_cadastro_usuario.nome.data,
                email=form_cadastro_usuario.email.data,
                senha=senha_hash,
                tipo='admin',
                empresa_id=empresa_id
            )

            db.session.add(usuario)
            db.session.commit()

            session.pop('empresa_cadastro_id', None)
            session['cadastro_etapa'] = 'login'

            flash('Administrador cadastrado! Faça login.', 'alert-success')

            return redirect(url_for('home'))

    # ETAPA 3 - LOGIN
    if 'botao_submit_login_usuario' in request.form and form_login_usuario.validate_on_submit():

        usuario = Usuario.query.filter_by(
            email=form_login_usuario.email.data
        ).first()

        if usuario and bcrypt.check_password_hash(
            usuario.senha,
            form_login_usuario.senha.data
        ):

            login_user(usuario)

            flash('Login realizado com sucesso!', 'alert-success')

            return redirect(url_for('home'))

        flash('E-mail ou senha incorretos.', 'alert-danger')

        return redirect(url_for('home'))

    return render_template(
        'home.html',
        form_cadastro_empresa=form_cadastro_empresa,
        form_cadastro_usuario=form_cadastro_usuario,
        form_login_usuario=form_login_usuario,
        empresa_id=session.get('empresa_cadastro_id'),
        etapa=session.get('cadastro_etapa', 'empresa')
    )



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
            nome=form_cadastro_cliente.nome.data,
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