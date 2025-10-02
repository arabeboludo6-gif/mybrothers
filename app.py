from flask import Flask, render_template, request, redirect
import mysql.connector
import os
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

# Conexão MySQL usando variáveis de ambiente
try:
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASS', ''),
        database=os.environ.get('DB_NAME', 'mybrothers')
    )
    cursor = db.cursor(dictionary=True)
    logging.info("Conexão com banco OK")
except mysql.connector.Error as err:
    logging.error(f"Erro ao conectar no banco: {err}")
    raise

# Página inicial - mostrar posts
@app.route('/')
def index():
    try:
        cursor.execute("SELECT * FROM posts ORDER BY data DESC")
        posts = cursor.fetchall()
        return render_template("index.html", posts=posts)
    except mysql.connector.Error as err:
        logging.error(f"Erro ao buscar posts: {err}")
        return "Erro ao buscar posts no banco", 500

# Rota para postar
@app.route('/postar', methods=['POST'])
def postar():
    try:
        titulo = request.form['titulo']
        conteudo = request.form['conteudo']
        autor = request.form['autor']

        sql = "INSERT INTO posts (titulo, conteudo, autor) VALUES (%s, %s, %s)"
        values = (titulo, conteudo, autor)
        cursor.execute(sql, values)
        db.commit()
        return redirect('/')
    except mysql.connector.Error as err:
        logging.error(f"Erro ao postar: {err}")
        return "Erro ao criar post", 500

if __name__ == "__main__":
    # Host 0.0.0.0 = acessível na internet
    # Port = 5000 é padrão do Flask
    app.run(debug=True, host="0.0.0.0", port=5000)
