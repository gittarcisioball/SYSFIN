from database.connection import conectar


def criar_tabela_transacoes():
    """
    Cria a tabela de transações caso ela ainda
    não exista no banco de dados.
    """

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            descricao TEXT NOT NULL,
            categoria TEXT NOT NULL,
            tipo TEXT NOT NULL,
            valor REAL NOT NULL,
            criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conexao.commit()

    conexao.close()


def inicializar_banco():
    """
    Executa todas as funções necessárias para
    preparar o banco de dados do SYSFIN.
    """

    criar_tabela_transacoes()


if __name__ == "__main__":
    inicializar_banco()

    print(
        "Banco de dados do SYSFIN inicializado "
        "com sucesso!"
    )