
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
    # Consulta parametrizada: os dados não são
    # interpretados como parte da instrução SQL.
    consulta = """
        SELECT * FROM usuarios
        WHERE username = ? AND password = ?
    """

    cursor = conexao.cursor()
    cursor.execute(consulta, (username, password))

    return cursor.fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(banco, usuario, senha):
        print("Login realizado.")
    else:
        print("Credenciais inválidas.")
