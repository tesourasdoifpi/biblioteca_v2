import tkinter as tk
from tkinter import ttk, messagebox
from dao.categoria_dao import CategoriaDAO
from models.categoria import Categoria


class CategoriaView:

    def __init__(self, root, voltar):
        self.root = root
        self.dao = CategoriaDAO()
        self.voltar = voltar

        self.tela()

    def tela(self):
        self.limpar()

        tk.Label(self.root, text="Categorias", font=("Arial", 14, "bold")).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        self.tree = ttk.Treeview(frame, columns=("codigo", "descricao"), show="headings")
        self.tree.heading("codigo", text="Código")
        self.tree.heading("descricao", text="Descrição")
        self.tree.pack()

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Atualizar", command=self.carregar).grid(row=0, column=0)
        tk.Button(btn_frame, text="Editar", command=self.editar).grid(row=0, column=1)
        tk.Button(btn_frame, text="Excluir", command=self.excluir).grid(row=0, column=2)
        tk.Button(btn_frame, text="Voltar", command=self.voltar).grid(row=0, column=3)

        self.carregar()

    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for c in self.dao.listar():
            self.tree.insert("", "end", values=(c.codigo, c.descricao))

    def editar(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma categoria")
            return

        codigo, descricao = self.tree.item(item, "values")

        win = tk.Toplevel(self.root)
        win.title("Editar Categoria")

        tk.Label(win, text="Descrição").grid(row=0, column=0)

        entry = tk.Entry(win)
        entry.insert(0, descricao)
        entry.grid(row=0, column=1)

        def salvar():
            self.dao.atualizar(codigo, entry.get())
            win.destroy()
            self.carregar()

        tk.Button(win, text="Salvar", command=salvar).grid(row=1, column=0, columnspan=2)

    def excluir(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma categoria")
            return

        codigo, _ = self.tree.item(item, "values")

        if messagebox.askyesno("Confirmação", "Deseja excluir?"):
            self.dao.excluir(codigo)
            self.carregar()

    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()