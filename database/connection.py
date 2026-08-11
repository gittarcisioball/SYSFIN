import sqlite3
from pathlib import Path


PASTA_PROJETO = Path(__file__).resolve().parent.parent

PASTA_DADOS = PASTA_PROJETO / "data"

CAMINHO_BANCO = PASTA_DADOS / "sysfin.db"


def conectar():
    """
    Cria a pasta de dados, caso ainda não exista,
    e abre uma conexão com o banco SQLite do SYSFIN.
    """

    PASTA_DADOS.mkdir(
        parents=True,
        exist_ok=True
    )

    conexao = sqlite3.connect(
        CAMINHO_BANCO
    )

    conexao.row_factory = sqlite3.Row

    conexao.execute(
        "PRAGMA foreign_keys = ON"
    )

    return conexao