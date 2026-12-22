
import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO usuarios (username, password)
        VALUES ('admin', '123456')
    """)

    # VULNERABILIDADE INTENCIONAL:
    # SQL Injection por concatenação de strings.
    query = (
        "SELECT * FROM usuarios WHERE username = '"
        + usuario
        + "' AND password = '"
        + senha
        + "'"
    )

    cursor.execute(query)
    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return "Acesso permitido!"

    return "Acesso negado!"


if __name__ == "__main__":
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    print(fazer_login(usuario, senha))

