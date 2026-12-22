import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form["usuario"]
    senha = request.form["senha"]

    conexao = sqlite3.connect("laboratorio.db")

    consulta = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario +
        "' AND senha = '" + senha + "'"
    )

    resultado = conexao.execute(consulta).fetchone()
    conexao.close()

    if resultado:
        return "Login realizado"
    return "Usuario ou senha incorretos"

if __name__ == "__main__":
    app.run(debug=True)