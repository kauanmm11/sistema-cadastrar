from flask import Flask
from flask_wtf import CSRFProtect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SECRET_KEY'] = '79e957893f56c05518dde74be0d2255a'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dados_sistema.db'

csrf = CSRFProtect(app)
db = SQLAlchemy(app)

from app import routers