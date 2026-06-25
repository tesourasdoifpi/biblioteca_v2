import tkinter as tk
from tkinter import ttk, messagebox

from dao.livro_fisico_dao import LivroFisicoDAO


class LivroFisicoView:

    def __init__(self, root, voltar):
        self.root = root
        self.dao = LivroFisicoDAO()
        self.voltar = voltar

        self.tela()

    def tela(self):
        self.limpar()

        tk.Label(self.root, text="Livros Físicos", font=("Arial", 14, "bold")).pack(pady=10)

        self.tree = ttk.Treeview(self.root, columns=("isbn", "paginas", "peso"), show="headings")

        self.tree.heading("isbn", text="ISBN")
        self.tree.heading("paginas", text="Páginas")
        self.tree.heading("peso", text="Peso")

        self.tree.pack()

        tk.Button(self.root, text="Atualizar", command=self.carregar).pack()
        tk.Button(self.root, text="Voltar", command=self.voltar).pack()

        self.carregar()

    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for l in self.dao.listar():
            self.tree.insert("", "end", values=(l.isbn, l.paginas, l.peso))

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()