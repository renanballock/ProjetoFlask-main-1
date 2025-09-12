from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, IntegerField, DateField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from app.models import User, Livro
from app import db, bcrypt

class UserForm(FlaskForm):
    nome = StringField('Nome', validators=[DataRequired()])
    sobrenome = StringField('Sobrenome', validators=[DataRequired()])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired()])
    confirmacao_senha = PasswordField('Confirme a Senha', validators=[DataRequired(), EqualTo('senha')])
    btnSubmit = SubmitField('Cadastrar')

    def validate_email(self, email):
        if User.query.filter_by(email=email.data).first():
            raise ValidationError('E-mail já cadastrado.')

    def save(self):
        hashed_senha = bcrypt.generate_password_hash(self.senha.data).decode('utf-8')
        user = User(
            nome=self.nome.data,
            sobrenome=self.sobrenome.data,
            email=self.email.data,
            senha=hashed_senha
        )
        db.session.add(user)
        db.session.commit()
        return user


class LoginForm(FlaskForm):
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Senha', validators=[DataRequired()])
    btnSubmit = SubmitField('Login')

    def login(self):
        user = User.query.filter_by(email=self.email.data).first()
        if user and bcrypt.check_password_hash(user.senha, self.senha.data):
            return user
        raise ValidationError('Email ou senha incorretos.')


class LivroForm(FlaskForm):
    titulo = StringField('Título', validators=[DataRequired()])
    autor = StringField('Autor', validators=[DataRequired()])
    editora = StringField('Editora', validators=[DataRequired()])
    ano_publicacao = IntegerField('Ano de Publicação', validators=[DataRequired()])
    isbn = StringField('ISBN', validators=[DataRequired()])
    categoria = StringField('Categoria', validators=[DataRequired()])
    quantidade = IntegerField('Quantidade', validators=[DataRequired()])
    btnSubmit = SubmitField('Cadastrar')

    def save(self):
        livro = Livro(
            titulo=self.titulo.data,
            autor=self.autor.data,
            editora=self.editora.data,
            ano_publicacao=self.ano_publicacao.data,
            isbn=self.isbn.data,
            categoria=self.categoria.data,
            quantidade=self.quantidade.data
        )
        db.session.add(livro)
        db.session.commit()
        return livro


class EmprestimoForm(FlaskForm):
    livro_id = SelectField('Livro', coerce=int, validators=[DataRequired()])
    aluno_id = SelectField('Aluno', coerce=int, validators=[DataRequired()])
    data_devolucao_prevista = DateField('Data de Devolução Prevista', validators=[DataRequired()])
    btnSubmit = SubmitField('Registrar Empréstimo')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Preenche o select com os livros disponíveis
        self.livro_id.choices = [(livro.id, f"{livro.titulo} (Qtd: {livro.quantidade})") for livro in Livro.query.all()]
        # Preenche o select com os usuários
        self.aluno_id.choices = [(user.id, f"{user.nome} {user.sobrenome}") for user in User.query.all()]
