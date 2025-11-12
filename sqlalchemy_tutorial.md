## Aula: SQLAlchemy com Flask

### 1. Instalação

```bash
pip install flask flask_sqlalchemy
```

---

### 2. Configuração do Projeto

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///escola.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
```

---

### 3. Criando Tabelas e Relacionamentos

```python
class Aluno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer)
    matriculas = db.relationship('Matricula', backref='aluno', lazy=True)

class Curso(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    matriculas = db.relationship('Matricula', backref='curso', lazy=True)

class Matricula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey('aluno.id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('curso.id'), nullable=False)
```

---

### 4. Tipos de Dados Comuns

- `Integer`: números inteiros
- `String(n)`: texto com limite de caracteres
- `Text`: texto longo
- `Float`: números decimais
- `Boolean`: verdadeiro ou falso
- `DateTime`: data e hora

---

### 5. Criando o Banco

```python
with app.app_context():
    db.create_all()
```

---

### 6. Inserção de Dados

```python
novo_aluno = Aluno(nome="José", idade=20)
db.session.add(novo_aluno)
db.session.commit()
```

---

### 7. Atualização de Dados

```python
aluno = Aluno.query.get(1)
aluno.nome = "José da Silva"
db.session.commit()
```

---

### 8. Consulta de Dados

```python
todos = Aluno.query.all()
um = Aluno.query.filter_by(nome="José").first()
```

---

### 9. Exclusão de Dados

```python
aluno = Aluno.query.get(1)
db.session.delete(aluno)
db.session.commit()
```

---

### 10. Consultas com JOIN (Relacionamentos)

```python
# Alunos com seus cursos
resultados = db.session.query(Aluno.nome, Curso.nome).join(Matricula).join(Curso).all()
```

---

###  11. Tópicos Avançados e Boas Práticas

- **Migrations**: use `Flask-Migrate` para versionar o banco
- **Validação de dados**: com `WTForms` ou `Marshmallow`
- **Serialização**: para APIs REST, use `Flask-RESTful` ou `Flask-Marshmallow`
- **Paginação**: `query.paginate(page, per_page, error_out=False)`
- **Filtros dinâmicos**: `filter(Aluno.idade > 18, Aluno.nome.like("J%"))`

---


## 🧪 Projeto: Sistema de Gestão Escolar

### 🎯 Objetivo
Criar uma aplicação web com:
- Banco de dados MySQL
- Modelos com relacionamentos
- Rotas para CRUD (Create, Read, Update, Delete)
- API REST para Alunos, Cursos e Matrículas

---

## 📁 Estrutura do Projeto

```
escola/
├── app.py
├── models.py
├── config.py
└── requirements.txt
```

---

### ⚙️ `config.py` – Configuração do Flask e MySQL

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://usuario:senha@localhost/escola'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
```

---

### 🧬 `models.py` – Modelos e Relacionamentos

```python
from config import db

class Aluno(db.Model):
    __tablename__ = 'alunos'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer)
    matriculas = db.relationship('Matricula', backref='aluno', lazy=True)

class Curso(db.Model):
    __tablename__ = 'cursos'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    matriculas = db.relationship('Matricula', backref='curso', lazy=True)

class Matricula(db.Model):
    __tablename__ = 'matriculas'
    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey('alunos.id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.id'), nullable=False)
```

---

### 🚀 `app.py` – Rotas da API REST

```python
from config import app, db
from models import Aluno, Curso, Matricula
from flask import request, jsonify

@app.route('/api/alunos', methods=['POST'])
def criar_aluno_api():
    dados = request.json
    aluno = Aluno(nome=dados['nome'], idade=dados['idade'])
    db.session.add(aluno)
    db.session.commit()
    return jsonify({'id': aluno.id})

@app.route('/api/alunos', methods=['GET'])
def listar_alunos_api():
    alunos = Aluno.query.all()
    return jsonify([{'id': a.id, 'nome': a.nome, 'idade': a.idade} for a in alunos])

@app.route('/api/matriculas', methods=['POST'])
def criar_matricula_api():
    dados = request.json
    matricula = Matricula(aluno_id=dados['aluno_id'], curso_id=dados['curso_id'])
    db.session.add(matricula)
    db.session.commit()
    return jsonify({'id': matricula.id})

@app.route('/api/relatorio', methods=['GET'])
def relatorio_api():
    resultado = db.session.query(Aluno.nome, Curso.nome)\
        .join(Matricula).join(Curso).all()
    return jsonify([{'aluno': r[0], 'curso': r[1]} for r in resultado])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
```

---

### 📦 `requirements.txt`

```
flask
flask_sqlalchemy
pymysql
```

---

# Interface HTML projeto Flask + SQLAlchemy + MySQL. 

Isso permitirá que os usuários interajam com o sistema escolar por meio de páginas web
— como formulários para cadastrar alunos, visualizar cursos e realizar matrículas.



## 🧱 Estrutura do Projeto com Templates

```
escola/
├── app.py
├── models.py
├── config.py
├── templates/
│   ├── index.html
│   ├── alunos.html
│   ├── novo_aluno.html
│   └── relatorio.html
```

---

## 1. Habilitando o uso de templates no `app.py`

```python
from flask import Flask, render_template, request, redirect, url_for
from config import app, db
from models import Aluno, Curso, Matricula
```

---

## 2. Página inicial – `index.html`

```html
<!DOCTYPE html>
<html>
<head><title>Escola</title></head>
<body>
  <h1>Bem-vindo à Escola</h1>
  <ul>
    <li><a href="{{ url_for('listar_alunos') }}">Alunos</a></li>
    <li><a href="{{ url_for('novo_aluno') }}">Cadastrar Aluno</a></li>
    <li><a href="{{ url_for('relatorio') }}">Relatório de Matrículas</a></li>
  </ul>
</body>
</html>
```

---

## 3. Listar alunos – `alunos.html`

```html
<h2>Lista de Alunos</h2>
<ul>
  {% for aluno in alunos %}
    <li>{{ aluno.nome }} ({{ aluno.idade }} anos)</li>
  {% endfor %}
</ul>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 4. Formulário de novo aluno – `novo_aluno.html`

```html
<h2>Cadastrar Novo Aluno</h2>
<form method="post">
  Nome: <input type="text" name="nome"><br>
  Idade: <input type="number" name="idade"><br>
  <input type="submit" value="Cadastrar">
</form>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 5. Relatório de matrículas – `relatorio.html`

```html
<h2>Relatório de Matrículas</h2>
<ul>
  {% for item in relatorio %}
    <li>{{ item.aluno }} está matriculado em {{ item.curso }}</li>
  {% endfor %}
</ul>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 🚀 6. Rotas com renderização de templates – `app.py`

```python
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/alunos')
def listar_alunos():
    alunos = Aluno.query.all()
    return render_template('alunos.html', alunos=alunos)

@app.route('/novo_aluno', methods=['GET', 'POST'])
def novo_aluno():
    if request.method == 'POST':
        nome = request.form['nome']
        idade = request.form['idade']
        aluno = Aluno(nome=nome, idade=idade)
        db.session.add(aluno)
        db.session.commit()
        return redirect(url_for('listar_alunos'))
    return render_template('novo_aluno.html')

@app.route('/relatorio')
def relatorio():
    dados = db.session.query(Aluno.nome.label('aluno'), Curso.nome.label('curso'))\
        .select_from(Matricula)\
        .join(Aluno, Matricula.aluno_id == Aluno.id)\
        .join(Curso, Matricula.curso_id == Curso.id)\
        .all()
    return render_template('relatorio.html', relatorio=dados)
```

---

## Pronto para rodar!

No Pycharm, selecione "Run 'app.py'" no menu ou pressione Shift+F10.

Se estiver no terminal, execute com:

```bash
python app.py
```

Acesse `http://localhost:5000` no navegador para ver a interface funcionando.

---

# Adicionar formulários HTML para **cadastrar cursos** e **realizar matrículas**

---

## 📁 Estrutura Atualizada

```
escola/
├── app.py
├── models.py
├── config.py
├── templates/
│   ├── index.html
│   ├── alunos.html
│   ├── novo_aluno.html
│   ├── cursos.html
│   ├── novo_curso.html
│   ├── nova_matricula.html
│   └── relatorio.html
```

---

## 1. Formulário para cadastrar cursos – `novo_curso.html`

```html
<h2>Cadastrar Novo Curso</h2>
<form method="post">
  Nome do Curso: <input type="text" name="nome"><br>
  <input type="submit" value="Cadastrar">
</form>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 2. Listar cursos – `cursos.html`

```html
<h2>Lista de Cursos</h2>
<ul>
  {% for curso in cursos %}
    <li>{{ curso.nome }}</li>
  {% endfor %}
</ul>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 3. Formulário de matrícula – `nova_matricula.html`

```html
<h2>Nova Matrícula</h2>
<form method="post">
  Aluno:
  <select name="aluno_id">
    {% for aluno in alunos %}
      <option value="{{ aluno.id }}">{{ aluno.nome }}</option>
    {% endfor %}
  </select><br>

  Curso:
  <select name="curso_id">
    {% for curso in cursos %}
      <option value="{{ curso.id }}">{{ curso.nome }}</option>
    {% endfor %}
  </select><br>

  <input type="submit" value="Matricular">
</form>
<a href="{{ url_for('index') }}">Voltar</a>
```

---

## 4. Rotas no `app.py`

```python
@app.route('/cursos')
def listar_cursos():
    cursos = Curso.query.all()
    return render_template('cursos.html', cursos=cursos)

@app.route('/novo_curso', methods=['GET', 'POST'])
def novo_curso():
    if request.method == 'POST':
        nome = request.form['nome']
        curso = Curso(nome=nome)
        db.session.add(curso)
        db.session.commit()
        return redirect(url_for('listar_cursos'))
    return render_template('novo_curso.html')

@app.route('/nova_matricula', methods=['GET', 'POST'])
def nova_matricula():
    alunos = Aluno.query.all()
    cursos = Curso.query.all()
    if request.method == 'POST':
        aluno_id = request.form['aluno_id']
        curso_id = request.form['curso_id']
        matricula = Matricula(aluno_id=aluno_id, curso_id=curso_id)
        db.session.add(matricula)
        db.session.commit()
        return redirect(url_for('relatorio'))
    return render_template('nova_matricula.html', alunos=alunos, cursos=cursos)
```

## 5. Adicionar no `index.html`:

```html
    <li><a href="{{ url_for('novo_curso') }}">Cadastrar cursos</a></li>
    <li><a href="{{ url_for('listar_cursos') }}">Visualizar cursos</a></li>
    <li><a href="{{ url_for('nova_matricula') }}">Matricular alunos</a></li>
```
---

## Resultado

Agora você pode:
- Cadastrar cursos via `/novo_curso`
- Visualizar cursos em `/cursos`
- Matricular alunos em `/nova_matricula`

---

# Flask com SQLAlchemy usando **Bootstrap**

## 1. Como incluir o Bootstrap

Adicione o seguinte trecho dentro da `<head>` de todos os seus arquivos HTML:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
```

---

## 2. Exemplo de página inicial com Bootstrap – `index.html`

```html
<!DOCTYPE html>
<html>
<head>
  <title>Escola</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
  <h1 class="mb-4">🏫 Sistema Escolar</h1>
  <div class="list-group">
    <a href="{{ url_for('listar_alunos') }}" class="list-group-item list-group-item-action">👨‍🎓 Alunos</a>
    <a href="{{ url_for('novo_aluno') }}" class="list-group-item list-group-item-action">➕ Cadastrar Aluno</a>
    <a href="{{ url_for('listar_cursos') }}" class="list-group-item list-group-item-action">📚 Cursos</a>
    <a href="{{ url_for('novo_curso') }}" class="list-group-item list-group-item-action">➕ Cadastrar Curso</a>
    <a href="{{ url_for('nova_matricula') }}" class="list-group-item list-group-item-action">📝 Nova Matrícula</a>
    <a href="{{ url_for('relatorio') }}" class="list-group-item list-group-item-action">📊 Relatório de Matrículas</a>
  </div>
</body>
</html>
```

---

## 3. Formulário com Bootstrap – `novo_aluno.html`

```html
<!DOCTYPE html>
<html>
<head>
  <title>Novo Aluno</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
  <h2 class="mb-4">Cadastrar Novo Aluno</h2>
  <form method="post">
    <div class="mb-3">
      <label class="form-label">Nome</label>
      <input type="text" name="nome" class="form-control">
    </div>
    <div class="mb-3">
      <label class="form-label">Idade</label>
      <input type="number" name="idade" class="form-control">
    </div>
    <button type="submit" class="btn btn-primary">Cadastrar</button>
    <a href="{{ url_for('index') }}" class="btn btn-secondary">Voltar</a>
  </form>
</body>
</html>
```

---

## 4. Relatório com Bootstrap – `relatorio.html`

```html
<!DOCTYPE html>
<html>
<head>
  <title>Relatório</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
  <h2 class="mb-4">Relatório de Matrículas</h2>
  <ul class="list-group">
    {% for item in relatorio %}
      <li class="list-group-item">{{ item.aluno }} está matriculado em {{ item.curso }}</li>
    {% endfor %}
  </ul>
  <a href="{{ url_for('index') }}" class="btn btn-secondary mt-3">Voltar</a>
</body>
</html>
```
## 5. Relatório com Bootstrap – `alunos.html`

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title></title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
<h2 class="mb-4">Lista de Alunos</h2>
<ul class="list-group">
  {% for aluno in alunos %}
    <li class="list-group-item">{{ aluno.nome }} ({{ aluno.idade }} anos)</li>
  {% endfor %}
</ul>
<a href="{{ url_for('index') }}" class="btn btn-secondary mt-3">Voltar</a>
</body>
</html>
```

## 6. Relatório com Bootstrap – `alunos.html`

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title></title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
<h2 class="mb-4">Lista de Alunos</h2>
<ul class="list-group">
  {% for aluno in alunos %}
    <li class="list-group-item">{{ aluno.nome }} ({{ aluno.idade }} anos)</li>
  {% endfor %}
</ul>
<a href="{{ url_for('index') }}" class="btn btn-secondary mt-3">Voltar</a>
</body>
</html>
```

---


