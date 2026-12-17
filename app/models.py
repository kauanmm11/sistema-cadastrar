from app import db, login_maneger
from flask_login import UserMixin
from datetime import datetime

@login_maneger.user_loader
def load_usuario(id_usuario):
    return Usuario.query.get(int(id_usuario))

class Empresa(db.Model):
    __tablename__ = "empresas"

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)
    cnpj = db.Column(db.String(18), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True)
    telefone = db.Column(db.String(20))

    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    usuarios = db.relationship("Usuario", back_populates="empresa")
    fornecedores = db.relationship("Fornecedor", back_populates="empresa")
    clientes = db.relationship("Cliente", back_populates="empresa")
    produtos = db.relationship("Produto", back_populates="empresa")

class Usuario(db.Model, UserMixin):
    __tablename__ = "usuarios"

    __table_args__ = (
    db.UniqueConstraint(
        "empresa_id",
        "email",
        name="uq_usuario_empresa_email"
    ),
    )

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    senha = db.Column(db.String(255), nullable=False)

    tipo = db.Column(db.String(30), nullable=False)

    empresa_id = db.Column(
        db.Integer,
        db.ForeignKey("empresas.id"),
        nullable=False
    )

    empresa = db.relationship("Empresa", back_populates="usuarios")

class Fornecedor(db.Model):
    __tablename__ = "fornecedores"

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)
    cnpj = db.Column(db.String(18))
    email = db.Column(db.String(150))
    telefone = db.Column(db.String(20))
    endereco = db.Column(db.String(255))

    empresa_id = db.Column(
        db.Integer,
        db.ForeignKey("empresas.id"),
        nullable=False
    )

    empresa = db.relationship("Empresa", back_populates="fornecedores")


class Cliente(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)
    cpf_cnpj = db.Column(db.String(18))
    email = db.Column(db.String(150))
    telefone = db.Column(db.String(20))

    empresa_id = db.Column(
        db.Integer,
        db.ForeignKey("empresas.id"),
        nullable=False
    )

    empresa = db.relationship("Empresa", back_populates="clientes")


class Produto(db.Model):
    __tablename__ = "produtos"

    __table_args__ = (
    db.UniqueConstraint(
        "empresa_id",
        "codigo",
        name="uq_produto_empresa_codigo"
    ),
    )

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)
    descricao = db.Column(db.Text)
    codigo = db.Column(db.String(50))
    preco_compra = db.Column(db.Numeric(10, 2))
    preco_venda = db.Column(db.Numeric(10, 2))

    empresa_id = db.Column(
        db.Integer,
        db.ForeignKey("empresas.id"),
        nullable=False
    )

    empresa = db.relationship("Empresa", back_populates="produtos")

    estoque = db.relationship(
        "Estoque",
        back_populates="produto",
        uselist=False
    )


class Estoque(db.Model):
    __tablename__ = "estoques"

    id = db.Column(db.Integer, primary_key=True)

    quantidade = db.Column(db.Integer, default=0)
    estoque_minimo = db.Column(db.Integer, default=0)

    produto_id = db.Column(
        db.Integer,
        db.ForeignKey("produtos.id"),
        unique=True,
        nullable=False
    )

    produto = db.relationship("Produto", back_populates="estoque")



class Movimentacao(db.Model):
    __tablename__ = "movimentacoes"

    id = db.Column(db.Integer, primary_key=True)

    tipo = db.Column(db.String(20), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)

    descricao = db.Column(db.Text)

    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    produto = db.relationship("Produto")
    usuario = db.relationship("Usuario")

    produto_id = db.Column(
        db.Integer,
        db.ForeignKey("produtos.id"),
        nullable=False
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id"),
        nullable=False
    )