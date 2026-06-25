from database.db import conectar
from models.livro import Livro
from models.editora import Editora
from models.categoria import Categoria
from models.autor import Autor


class LivroDAO:

    def salvar(self, livro: Livro):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO livro (
                isbn, titulo, ano,
                editora_id, categoria_codigo,
                quantidade_exemplares, preco, tipo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            livro.isbn,
            livro.titulo,
            livro.ano,
            livro.editora.id if hasattr(livro.editora, "id") else None,
            livro.categoria.codigo,
            livro.quantidade_exemplares,
            livro.preco,
            "BASE"
        ))

        conn.commit()
        conn.close()

    def excluir(self, isbn):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM livro WHERE isbn = ?", (isbn,))

        conn.commit()
        conn.close()
        
    def listar(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT isbn, titulo, ano, quantidade_exemplares, preco
            FROM livro
        """)

        rows = cursor.fetchall()
        conn.close()

        livros = []

        for isbn, titulo, ano, qtd, preco in rows:
            livro = Livro(
                isbn=isbn,
                titulo=titulo,
                ano=ano,
                editora=None,
                quantidade_exemplares=qtd,
                preco=preco,
                categoria=None,
                autores=[]
            )
            livros.append(livro)

        return livros