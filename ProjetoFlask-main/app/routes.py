from flask import render_template, redirect, url_for, request
from app import app, db
from app.forms import UserForm, LoginForm, LivroForm, EmprestimoForm
from app.models import User, Livro, Emprestimo
from flask_login import login_user, logout_user, current_user, login_required
from datetime import datetime

@app.route('/', methods=['GET', 'POST'])
def home():
    form = LoginForm()
    if form.validate_on_submit():
        user = form.login()
        login_user(user)
        return redirect(url_for('home'))
    return render_template('index.html', form=form)

@app.route('/cadastro/', methods=['GET', 'POST'])
def cadastro():
    form = UserForm()
    if form.validate_on_submit():
        user = form.save()
        login_user(user)
        return redirect(url_for('home'))
    return render_template('cadastro.html', form=form)

@app.route('/logout/')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

# -------------------- Livros -------------------- #
@app.route('/livro/novo/', methods=['GET', 'POST'])
@login_required
def cadastroLivro():
    form = LivroForm()
    if form.validate_on_submit():
        form.save()
        return redirect(url_for('listaLivros'))
    return render_template('cadastroLivro.html', form=form)

@app.route('/livro/lista/')
@login_required
def listaLivros():
    livros = Livro.query.all()
    return render_template('listaLivros.html', livros=livros)

@app.route('/livro/<int:id>/')
@login_required
def detalhe_livro(id):
    livro = Livro.query.get_or_404(id)
    return render_template('detalheLivro.html', livro=livro)

# -------------------- Empréstimos -------------------- #
@app.route('/emprestimo/novo/', methods=['GET', 'POST'])
@login_required
def emprestimo_novo():
    form = EmprestimoForm()
    if form.validate_on_submit():
        emprestimo = Emprestimo(
            livro_id=form.livro_id.data,
            aluno_id=form.aluno_id.data,
            data_devolucao_prevista=form.data_devolucao_prevista.data
        )
        db.session.add(emprestimo)
        db.session.commit()
        return redirect(url_for('listaEmprestimos'))
    return render_template('emprestimos.html', form=form)

@app.route('/emprestimos/')
@login_required
def listaEmprestimos():
    emprestimos = Emprestimo.query.all()
    now = datetime.now()
    return render_template('listaEmprestimos.html', emprestimos=emprestimos, now=now)
