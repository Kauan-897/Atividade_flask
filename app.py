from flask import Flask, render_template, request, redirect, url_for
from config import app, db
from models import Aluno, Curso, Matricula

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

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)