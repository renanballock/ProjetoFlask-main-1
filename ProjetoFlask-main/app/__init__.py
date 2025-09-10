from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os
from pathlib import Path

# Caminho absoluto para o .env
dotenv_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path)

app = Flask(__name__)
print("DATABASE_URI:", os.getenv('DATABASE_URI'))  # DEBUG
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['UPLOAD_FOLDER'] = 'static/data/post'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
login_manager = LoginManager(app)
login_manager.login_view = 'home'
bcrypt = Bcrypt(app)

from app import models, routes
