import tkinter as tk
from tkinter import ttk, messagebox

from dao.autor_dao import AutorDAO
from models.autor import Autor


class AutorView:

    def __init__(self, root, voltar):
        self.root = root
        self.dao = AutorDAO()
        self.voltar = voltar

        self.tela()

    def tela(self):
        self.limpar()

        tk.Label(self.root, text="Autores", font=("Arial", 14, "bold")).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        self.tree = ttk.Treeview(frame, columns=("passaporte", "nome"), show="headings")

        self.tree.heading("passaporte", text="Passaporte")
        self.tree.heading("nome", text="Nome")

        self.tree.pack()

        btn = tk.Frame(self.root)
        btn.pack(pady=10)

        tk.Button(btn, text="Atualizar", command=self.carregar).grid(row=0, column=0)
        tk.Button(btn, text="Excluir", command=self.excluir).grid(row=0, column=1)
        tk.Button(btn, text="Voltar", command=self.voltar).grid(row=0, column=2)

        self.carregar()

    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for a in self.dao.listar():
            self.tree.insert("", "end", values=(a.passaporte, a.nome))

    def excluir(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione um autor")
            return

        passaporte, _ = self.tree.item(item, "values")

        if messagebox.askyesno("Confirmação", "Excluir autor?"):
            self.dao.excluir(passaporte)
            self.carregar()

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()