from database.connection import conectar


def listar_tabelas():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
        """
    )

    tabelas = cursor.fetchall()

    conexao.close()

    return tabelas


if __name__ == "__main__":
    tabelas_encontradas = listar_tabelas()

    print("Tabelas encontradas:")

    for tabela in tabelas_encontradas:
        print(f"- {tabela['name']}")