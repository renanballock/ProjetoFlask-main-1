from flask import render_template, redirect, url_for, request, flash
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


# ------------------- LIVROS -------------------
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


# ------------------- EMPRÉSTIMOS -------------------
@app.route('/emprestimo/novo/', methods=['GET', 'POST'])
@login_required
def emprestimo_novo():
    form = EmprestimoForm()
    if form.validate_on_submit():
        livro = Livro.query.get(form.livro_id.data)

        if not livro:
            flash("Livro não encontrado.", "danger")
            return redirect(url_for('listaLivros'))

        if livro.quantidade <= 0:
            flash("Não há exemplares disponíveis deste livro.", "warning")
            return redirect(url_for('listaLivros'))

        # Reduz quantidade
        livro.quantidade -= 1

        emprestimo = Emprestimo(
            livro_id=form.livro_id.data,
            aluno_id=form.aluno_id.data,
            data_devolucao_prevista=form.data_devolucao_prevista.data
        )
        db.session.add(emprestimo)
        db.session.commit()

        flash("Empréstimo realizado com sucesso!", "success")
        return redirect(url_for('listaEmprestimos'))
    return render_template('emprestimos.html', form=form)


@app.route('/emprestimos/')
@login_required
def listaEmprestimos():
    emprestimos = Emprestimo.query.all()
    now = datetime.now()
    return render_template('listaEmprestimos.html', emprestimos=emprestimos, now=now)


# ------------------- DEVOLUÇÃO -------------------
@app.route('/emprestimo/<int:id>/devolver/')
@login_required
def devolver_emprestimo(id):
    emprestimo = Emprestimo.query.get_or_404(id)

    if emprestimo.devolvido:
        flash("Este livro já foi devolvido.", "info")
        return redirect(url_for('listaEmprestimos'))

    livro = Livro.query.get(emprestimo.livro_id)
    if livro:
        livro.quantidade += 1

    emprestimo.devolvido = True
    emprestimo.data_devolucao_real = datetime.now()

    db.session.commit()

    flash("Livro devolvido com sucesso!", "success")
    return redirect(url_for('listaEmprestimos'))
