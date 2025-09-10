# populate_db.py
from app import app, db
from app.models import User, Contato, Post, PostEmprestimos
from flask_bcrypt import generate_password_hash

with app.app_context():
    # Limpando tabelas antes de popular (opcional)
    db.drop_all()
    db.create_all()

    # --- Usuários ---
    u1 = User(
        nome="Gabriel",
        sobrenome="Silva",
        email="gabriel@example.com",
        senha=generate_password_hash("senha123").decode('utf-8')
    )
    u2 = User(
        nome="Caroline",
        sobrenome="Santos",
        email="caroline@example.com",
        senha=generate_password_hash("senha456").decode('utf-8')
    )

    db.session.add_all([u1, u2])
    db.session.commit()

    # --- Contatos / Empréstimos ---
    c1 = Contato(nome="Lucas Oliveira", email="lucas@example.com", assunto="Empréstimo", mensagem="Quero pegar o livro X.")
    c2 = Contato(nome="Mariana Costa", email="mariana@example.com", assunto="Empréstimo", mensagem="Quero pegar o livro Y.")
    db.session.add_all([c1, c2])
    db.session.commit()

    # --- Livros (Posts) ---
    p1 = Post(mensagem="Livro Python para iniciantes", user_id=u1.id)
    p2 = Post(mensagem="Livro Flask Avançado", user_id=u2.id)
    p3 = Post(mensagem="Livro SQL e Banco de Dados", user_id=u1.id)
    db.session.add_all([p1, p2, p3])
    db.session.commit()

    # --- Empréstimos ---
    e1 = PostEmprestimos(comentario="Emprestado por 7 dias", user_id=u2.id, post_id=p1.id)
    e2 = PostEmprestimos(comentario="Emprestado por 5 dias", user_id=u1.id, post_id=p2.id)
    db.session.add_all([e1, e2])
    db.session.commit()

    print("Banco de dados populado com sucesso!")
