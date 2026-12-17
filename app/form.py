from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, SubmitField, FloatField, SelectField, TextAreaField, DecimalField
from wtforms.validators import Email, EqualTo, DataRequired, Length, Optional, NumberRange


class EmpresaForm(FlaskForm):

    nome = StringField(
        "Nome da empresa",
        validators=[
            DataRequired(),
            Length(max=150)
        ]
    )

    cnpj = StringField(
        "CNPJ",
        validators=[
            DataRequired(),
            Length(min=14, max=18)
        ]
    )

    email = StringField(
        "E-mail",
        validators=[
            Email(),
            Length(max=150)
        ]
    )

    telefone = StringField(
        "Telefone",
        validators=[
            Length(max=20)
        ]
    )

    btn_submit_empresa = SubmitField("Cadastrar empresa")

class FormLoginUsuario(FlaskForm):
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(min=8, max=20)])
    botao_submit_login_usuario = SubmitField('Confirmar Login do Usuario')

class UsuarioForm(FlaskForm):

    nome = StringField(
        "Nome completo",
        validators=[DataRequired(), Length(max=150)]
    )

    email = StringField(
        "E-mail",
        validators=[DataRequired(), Email()]
    )

    senha = PasswordField(
        "Senha",
        validators=[DataRequired(), Length(min=8, max=20)]
    )

    confirmar = PasswordField('Confirmar Senha', validators=[DataRequired(), EqualTo('senha')])

    tipo = SelectField(
        "Tipo de Usuário",
        choices=[
            ("administrador", "Administrador"),
            ("gerente", "Gerente"),
            ("funcionario", "Funcionário")
        ],
        validators=[DataRequired()]
    )
    
    botao_submit_cadastrar_usuario = SubmitField('Cadastrar Usuario')


class FornecedorForm(FlaskForm):

    nome = StringField(
        "Nome do fornecedor",
        validators=[DataRequired(), Length(max=150)]
    )

    cnpj = StringField(
        "CNPJ",
        validators=[Optional(), Length(max=18)]
    )

    email = StringField(
        "E-mail",
        validators=[Optional(), Email()]
    )

    telefone = StringField(
        "Telefone",
        validators=[Optional(), Length(max=20)]
    )

    endereco = StringField(
        "Endereço",
        validators=[Optional(), Length(max=255)]
    )

    btn_submit_fornecedor = SubmitField("Cadastrar fornecedor")


class ClienteForm(FlaskForm):

    nome = StringField(
        "Nome do cliente",
        validators=[DataRequired(), Length(max=150)]
    )

    cpf_cnpj = StringField(
        "CPF ou CNPJ",
        validators=[Optional(), Length(max=18)]
    )

    email = StringField(
        "E-mail",
        validators=[Optional(), Email()]
    )

    telefone = StringField(
        "Telefone",
        validators=[Optional(), Length(max=20)]
    )

    btn_submit_cliente = SubmitField("Cadastrar cliente")


class ProdutoForm(FlaskForm):

    nome = StringField(
        "Nome do produto",
        validators=[DataRequired(), Length(max=150)]
    )

    descricao = TextAreaField(
        "Descrição",
        validators=[Optional()]
    )

    codigo = StringField(
        "Código do produto",
        validators=[DataRequired(), Length(max=50)]
    )

    preco_compra = DecimalField(
        "Preço de compra",
        places=2,
        validators=[Optional(), NumberRange(min=0)]
    )

    preco_venda = DecimalField(
        "Preço de venda",
        places=2,
        validators=[Optional(), NumberRange(min=0)]
    )

    btn_submit_produto = SubmitField("Cadastrar produto")


class EstoqueForm(FlaskForm):

    quantidade = IntegerField(
        "Quantidade inicial",
        validators=[DataRequired(), NumberRange(min=0)]
    )

    estoque_minimo = IntegerField(
        "Estoque mínimo",
        validators=[DataRequired(), NumberRange(min=0)]
    )

    btn_submit_estoque = SubmitField("Cadastrar estoque")