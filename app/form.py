from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, SubmitField, FloatField
from wtforms.validators import Email, EqualTo, DataRequired, Length


class FormLoginfuncionario(FlaskForm):
    nome_funcionario = StringField('Nome Completo', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(6,20)])
    botao_submit_login_funcionario = SubmitField('Confirmar Login do Funcionario')

class FormCadastroFuncionario(FlaskForm):
    nome_funcionario = StringField('Nome Completo', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired(), Length(min=6,max=20)])
    confirmar = PasswordField('Confirmar Senha', validators=[DataRequired(), EqualTo('senha')])
    botao_submit_cadastrar_funcionario = SubmitField('Confirmar Cadastro do Funcionario')

class FormCadastroProduto(FlaskForm):
    nome_produto = StringField('Nome do Produto', validators=[DataRequired()])
    categoria = StringField('Categoria', validators=[DataRequired()])
    preco = FloatField('Preço', validators=[DataRequired()])
    qtd_produto = IntegerField('Quantidade do Produto', validators=[DataRequired()])
    botao_submit_produto = SubmitField('Confirmar Cadastro do Produto')

class FormCadastroCliente(FlaskForm):
    nome_cliente = StringField('Nome Completo', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    cidade = StringField('Cidade', validators=[DataRequired()])
    estado = StringField('Estado', validators=[DataRequired()])
    cpf = StringField('CPF', validators=[DataRequired(), Length(min=10,max=11)])
    botao_submit_cliente = SubmitField('Confirmar Cadastro do Cliente')