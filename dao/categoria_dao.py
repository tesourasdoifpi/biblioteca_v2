from database.db import conectar
from models.categoria import Categoria


class CategoriaDAO:

    def salvar(self, categoria: Categoria):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO categoria (descricao)
            VALUES (?)
        """, (categoria.descricao,))

        conn.commit()
        conn.close()

    def listar(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT codigo, descricao FROM categoria")
        rows = cursor.fetchall()

        conn.close()

        return [Categoria(codigo, descricao) for codigo, descricao in rows]

    def atualizar(self, codigo, descricao):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE categoria
            SET descricao = ?
            WHERE codigo = ?
        """, (descricao, codigo))

        conn.commit()
        conn.close()

    def excluir(self, codigo):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM categoria
            WHERE codigo = ?
        """, (codigo,))

        conn.commit()
        conn.close()