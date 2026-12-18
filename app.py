import sqlite3


def buscar_usuario(nome_usuario):
    try:
        with sqlite3.connect("usuarios.db") as conn:
            cursor = conn.cursor()
            query = "SELECT id, nome, email FROM usuarios WHERE nome = ?"
            cursor.execute(query, (nome_usuario,))
            resultado = cursor.fetchall()
            return resultado
    except sqlite3.Error as e:
        print(f"Erro na base de dados: {e}")
        return None


if __name__ == "__main__":
    entrada = input("Digite o nome do usuário: ")
    print(buscar_usuario(entrada))