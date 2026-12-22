import hashlib
import hmac
import secrets
import sqlite3

# Parâmetros do scrypt. O ideal é calibrar para ~100-500 ms por hash no hardware de produção.
SCRYPT_N = 2 ** 15
SCRYPT_R = 8
SCRYPT_P = 1
SCRYPT_DKLEN = 32
SCRYPT_SALT_BYTES = 16
SCRYPT_MAXMEM = 256 * 1024 * 1024

# Credencial de demonstração do laboratório. Em produção, este valor não deve existir no código.
SENHA_DEMO = "123456"


def hash_senha(senha):
    """Gera um hash scrypt com salt aleatório, autocontido e parametrizado."""
    salt = secrets.token_bytes(SCRYPT_SALT_BYTES)
    chave = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=SCRYPT_DKLEN,
        maxmem=SCRYPT_MAXMEM,
    )
    return f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}${salt.hex()}${chave.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Verifica a senha contra o hash usando comparação em tempo constante."""
    try:
        algoritmo, n, r, p, salt_hex, hash_hex = hash_armazenado.split("$")
        if algoritmo != "scrypt":
            return False
        n, r, p = int(n), int(r), int(p)
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
        chave = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=salt,
            n=n,
            r=r,
            p=p,
            dklen=len(esperado),
            maxmem=SCRYPT_MAXMEM,
        )
        return hmac.compare_digest(chave, esperado)
    except (ValueError, TypeError, MemoryError):
        return False


def fazer_login(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    try:
        cursor = conexao.cursor()

        cursor.execute("""
            CREATE TABLE usuarios (
                username TEXT,
                password TEXT
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM usuarios WHERE username = ?", ("admin",))
        if cursor.fetchone()[0] == 0:
            cursor.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("admin", hash_senha(SENHA_DEMO)),
            )

        consulta = "SELECT password FROM usuarios WHERE username = ?"
        cursor.execute(consulta, (usuario,))
        linha = cursor.fetchone()

        if linha and verificar_senha(senha, linha[0]):
            return "Acesso permitido!"

        return "Acesso negado!"
    finally:
        conexao.close()


if __name__ == "__main__":
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    print(fazer_login(usuario, senha))
