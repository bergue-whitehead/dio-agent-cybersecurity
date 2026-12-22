
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES (?, ?)",
        ("admin", "senha-laboratorio")
    )

    return conexao


def login(conexao, username, password):
    # Código propositalmente vulnerável:
    # concatenação de dados na consulta SQL.
    consulta = (
        "SELECT * FROM usuarios "
        f"WHERE username = '{username}' "
        f"AND password = '{password}'"
    )

    cursor = conexao.cursor()
    cursor.execute(consulta)

    return cursor.fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(banco, usuario, senha):
        print("Login realizado.")
    else:
        print("Credenciais inválidas.")
