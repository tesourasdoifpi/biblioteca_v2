import tkinter as tk
from tkinter import messagebox

from database.db import criar_tabela

from gui.editora_view import EditoraView
from gui.categoria_view import CategoriaView
from gui.nacionalidade_view import NacionalidadeView

from dao.editora_dao import EditoraDAO
from dao.livro_dao import LivroDAO

from models.editora import Editora


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Biblioteca")
        self.root.geometry("650x450")

        self.editora_dao = EditoraDAO()
        self.livro_dao = LivroDAO()

        criar_tabela()

        self.menu_principal()

    # =========================
    # MENU PRINCIPAL
    # =========================
    def menu_principal(self):
        self.limpar()

        tk.Label(
            self.root,
            text="📚 SISTEMA BIBLIOTECA",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        tk.Button(
            self.root,
            text="Cadastrar Editora",
            width=35,
            command=self.tela_cadastro_editora
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Listar Editoras",
            width=35,
            command=self.tela_listar_editoras
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Categorias",
            width=35,
            command=self.tela_categoria
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Nacionalidades",
            width=35,
            command=self.tela_nacionalidade
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="📊 Relatório de Livros (Polimorfismo)",
            width=35,
            command=self.tela_relatorio
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Sair",
            width=35,
            command=self.root.quit
        ).pack(pady=10)

    # =========================
    # TELAS EXTERNAS
    # =========================
    def tela_categoria(self):
        CategoriaView(self.root, self.menu_principal)

    def tela_nacionalidade(self):
        NacionalidadeView(self.root, self.menu_principal)

    def tela_listar_editoras(self):
        EditoraView(self.root, self.menu_principal)

    # =========================
    # CADASTRO EDITORA
    # =========================
    def tela_cadastro_editora(self):
        self.limpar()

        tk.Label(
            self.root,
            text="Cadastrar Editora",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="CNPJ").grid(row=0, column=0)
        self.cnpj_entry = tk.Entry(frame, width=30)
        self.cnpj_entry.grid(row=0, column=1)

        tk.Label(frame, text="Razão Social").grid(row=1, column=0)
        self.razao_entry = tk.Entry(frame, width=30)
        self.razao_entry.grid(row=1, column=1)

        tk.Button(
            self.root,
            text="Salvar",
            width=20,
            command=self.salvar_editora
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Voltar",
            width=20,
            command=self.menu_principal
        ).pack()

    def salvar_editora(self):
        cnpj = self.cnpj_entry.get()
        razao = self.razao_entry.get()

        if not cnpj or not razao:
            messagebox.showerror("Erro", "Preencha todos os campos")
            return

        editora = Editora(cnpj, razao)
        self.editora_dao.salvar(editora)

        messagebox.showinfo("Sucesso", "Editora cadastrada com sucesso!")

        self.cnpj_entry.delete(0, tk.END)
        self.razao_entry.delete(0, tk.END)

    # =========================
    # RELATÓRIO (POLIMORFISMO)
    # =========================
    def tela_relatorio(self):
        self.limpar()

        tk.Label(
            self.root,
            text="📊 Relatório da Biblioteca",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        livros = self.livro_dao.listar()

        total_valor = 0
        total_quantidade = 0

        for livro in livros:
            total_valor += livro.calcular_total()  # 🔥 POLIMORFISMO AQUI
            total_quantidade += livro.quantidade_exemplares

        tk.Label(
            self.root,
            text=f"Total de Exemplares: {total_quantidade}",
            font=("Arial", 12)
        ).pack(pady=5)

        tk.Label(
            self.root,
            text=f"Valor Total da Biblioteca: R$ {total_valor:.2f}",
            font=("Arial", 12, "bold")
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Voltar",
            command=self.menu_principal
        ).pack(pady=15)

    # =========================
    # UTIL
    # =========================
    def limpar(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()