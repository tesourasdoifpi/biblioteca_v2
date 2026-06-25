import tkinter as tk
from tkinter import ttk, messagebox

from dao.livro_digital_dao import LivroDigitalDAO


class LivroDigitalView:

    def __init__(self, root, voltar):
        self.root = root
        self.dao = LivroDigitalDAO()
        self.voltar = voltar

        self.tela()

    def tela(self):
        self.limpar()

        tk.Label(self.root, text="Livros Digitais", font=("Arial", 14, "bold")).pack(pady=10)

        self.tree = ttk.Treeview(self.root, columns=("isbn", "formato", "tamanho"), show="headings")

        self.tree.heading("isbn", text="ISBN")
        self.tree.heading("formato", text="Formato")
        self.tree.heading("tamanho", text="MB")

        self.tree.pack()

        tk.Button(self.root, text="Atualizar", command=self.carregar).pack()
        tk.Button(self.root, text="Voltar", command=self.voltar).pack()

        self.carregar()

    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for l in self.dao.listar():
            self.tree.insert("", "end", values=(l.isbn, l.formato, l.tamanho_mb))

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()