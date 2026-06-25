import tkinter as tk
from tkinter import ttk, messagebox

from dao.livro_dao import LivroDAO


class LivroView:

    def __init__(self, root, voltar):
        self.root = root
        self.dao = LivroDAO()
        self.voltar = voltar

        self.tela()

    def tela(self):
        self.limpar()

        tk.Label(self.root, text="Livros", font=("Arial", 14, "bold")).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        self.tree = ttk.Treeview(frame, columns=("isbn", "titulo", "ano"), show="headings")

        self.tree.heading("isbn", text="ISBN")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("ano", text="Ano")

        self.tree.pack()

        btn = tk.Frame(self.root)
        btn.pack(pady=10)

        tk.Button(btn, text="Atualizar", command=self.carregar).grid(row=0, column=0)
        tk.Button(btn, text="Excluir", command=self.excluir).grid(row=0, column=1)
        tk.Button(btn, text="Voltar", command=self.voltar).grid(row=0, column=2)

        self.carregar()

    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for l in self.dao.listar():
            self.tree.insert("", "end", values=(l.isbn, l.titulo, l.ano))

    def excluir(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione um livro")
            return

        isbn, _, _ = self.tree.item(item, "values")

        if messagebox.askyesno("Confirmação", "Excluir livro?"):
            self.dao.excluir(isbn)
            self.carregar()

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()