from app import db, login_manager
from flask_login import UserMixin
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    sobrenome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    posts = db.relationship('Post', backref='user', lazy=True)
    emprestimos = db.relationship('Emprestimo', backref='aluno', lazy=True)

class Livro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    autor = db.Column(db.String(50), nullable=False)
    editora = db.Column(db.String(50), nullable=False)
    ano_publicacao = db.Column(db.Integer, nullable=False)
    isbn = db.Column(db.String(20), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    emprestimos = db.relationship('Emprestimo', backref='livro', lazy=True)

class Emprestimo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    livro_id = db.Column(db.Integer, db.ForeignKey('livro.id'), nullable=False)
    aluno_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.now)
    data_devolucao_prevista = db.Column(db.DateTime, nullable=False)
    devolvido = db.Column(db.Boolean, default=False)
    # Novo campo para registrar quando realmente devolveu
    data_devolucao_real = db.Column(db.DateTime, nullable=True)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_criacao = db.Column(db.DateTime, default=datetime.now)
    mensagem = db.Column(db.String, nullable=True)
    imagem = db.Column(db.String, nullable=True, default='default.png')
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    comentarios = db.relationship('PostComentarios', backref='post', lazy=True)

class PostComentarios(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    comentario = db.Column(db.String, nullable=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.now)

class PostEmprestimos(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    emprestimo = db.Column(db.String, nullable=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.now)
