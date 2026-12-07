from flask import Flask
from flask_wtf import CSRFProtect
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)

app.config['SECRET_KEY'] = '79e957893f56c05518dde74be0d2255a'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dados_sistema.db'

csrf = CSRFProtect(app)
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

login_maneger = LoginManager(app)
login_maneger.login_view = 'login'


from app import routers