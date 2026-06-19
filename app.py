from flask import Flask, render_template, request, redirect,session,flash
import psycopg2
app = Flask(__name__)
app.secret_key = '123456'

def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="ActiveContato",
        user="postgres",
        password="senai",
        port="5432"
    )
    return banco



@app.route('/')
def inicio():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('index.html')

@app.route('/deslogar')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/about')
def about():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('about.html')


@app.route('/blog')
def blog():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('blog.html')


@app.route('/blog_details')
def blog_details():
    return render_template('blog_details.html')

@app.route('/contact')
def contact():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('contact.html')


@app.route("/contact/enviar", methods=["POST"])
def enviar_contato():
    nome = request.form.get('nome')
    email = request.form.get('email')
    assunto = request.form.get('assunto')
    mensagem = request.form.get('menssagem')
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("""
        INSERT INTO contato (nome, email, assunto, mensagem)
        values (%s,%s,%s,%s)
    """, (nome,email,assunto,mensagem))
    banco.commit()
    banco.close()
    return redirect('/contact')

@app.route('/portfolio')
def portfolio():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('portfolio.html')


@app.route('/portfolio_details')
def portifolio_details():
    return render_template('portifolio_details.html')

@app.route('/services')
def services():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('services.html')


@app.route('/team')
def team():
    if 'usuario_id' not in session:
        return redirect('/login')
    return render_template('team.html')


@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/cadastro')
def cadastro():
    return render_template('cadastrar.html')

@app.route('/termos.html')
def termo():
    return render_template('termos.htmal')
@app.route('/privacidade')
def pravacidade():
    return render_template('privacidade.html')
@app.route('/autenticar', methods=['POST'])
def autenticar():
    email = request.form.get('email')
    assunto = request.form.get('email')
    senha = request.form.get('senha')
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("""
    SELECT id, nome
    FROM usuario
    WHERE email = %s AND senha = %s
""", (email,senha))
    usuario = cursor.fetchone()
    banco.close()
    if usuario:
        session['usuario_id']=usuario[0]
        session['usuario_nome']=usuario[1]
        return redirect('/')
    else:
        flash('Login Invalido')
        return redirect('/login')
    
@app.route('/criar', methods=['POST'])
def criar():
    nome = request.form.get('nome')
    sobrenome = request.form.get('sobrenome')
    email = request.form.get('email')
    senha = request.form.get('senha')
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''
    INSERT INTO usuario (nome, sobrenome, email, senha)
    values (%s, %s, %s, %s)''')
    banco.commit()
    banco.close()
    return redirect('/login')



if __name__ == '__main__':
    app.run()
