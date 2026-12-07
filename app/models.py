from app import db, login_maneger
from flask_login import UserMixin

@login_maneger.user_loader
def load_funcionario(id_funcionario):
    return Funcionario.query.get(int(id_funcionario))

class Funcionario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome_funcionario = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    senha = db.Column(db.Integer, nullable=False)

class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome_produto = db.Column(db.String, nullable=False)
    categoria = db.Column(db.String, nullable=False)
    preco = db.Column(db.Float, nullable=False)
    qtd_produto = db.Column(db.Integer, nullable=False)

class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome_cliente = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    cidade = db.Column(db.String, nullable=False)
    estado = db.Column(db.String, nullable=False)
    cpf = db.Column(db.String, nullable=False)