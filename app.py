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

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)