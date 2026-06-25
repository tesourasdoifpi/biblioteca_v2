import tkinter as tk
from tkinter import ttk, messagebox

from dao.editora_dao import EditoraDAO


class EditoraView:

    def __init__(self, root, voltar_menu):
        self.root = root
        self.dao = EditoraDAO()
        self.voltar_menu = voltar_menu

        self.tela()

    # =========================
    # TELA
    # =========================
    def tela(self):
        self.limpar()

        tk.Label(
            self.root,
            text="Editoras",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        self.tree = ttk.Treeview(frame, columns=("cnpj", "razao"), show="headings")

        self.tree.heading("cnpj", text="CNPJ")
        self.tree.heading("razao", text="Razão Social")

        self.tree.column("cnpj", width=150)
        self.tree.column("razao", width=250)

        self.tree.pack()

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Atualizar", command=self.carregar).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Editar", command=self.editar).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Excluir", command=self.excluir).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Voltar", command=self.voltar_menu).grid(row=0, column=3, padx=5)

        self.carregar()

    # =========================
    # CARREGAR
    # =========================
    def carregar(self):
        self.tree.delete(*self.tree.get_children())

        for e in self.dao.listar():
            self.tree.insert("", "end", values=(e.cnpj, e.razao_social))

    # =========================
    # EDITAR
    # =========================
    def editar(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma editora")
            return

        cnpj, razao = self.tree.item(item, "values")

        win = tk.Toplevel(self.root)
        win.title("Editar Editora")

        tk.Label(win, text="CNPJ").grid(row=0, column=0)
        tk.Entry(win, state="disabled", value=cnpj).grid(row=0, column=1)

        tk.Label(win, text="Razão Social").grid(row=1, column=0)

        entry = tk.Entry(win)
        entry.insert(0, razao)
        entry.grid(row=1, column=1)

        def salvar():
            if not entry.get():
                messagebox.showerror("Erro", "Campo obrigatório")
                return

            self.dao.atualizar(cnpj, entry.get())
            win.destroy()
            self.carregar()

        tk.Button(win, text="Salvar", command=salvar).grid(row=2, column=0, columnspan=2)

    # =========================
    # EXCLUIR
    # =========================
    def excluir(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma editora")
            return

        cnpj, _ = self.tree.item(item, "values")

        if messagebox.askyesno("Confirmação", "Deseja excluir?"):
            self.dao.excluir(cnpj)
            self.carregar()

    # =========================
    # LIMPAR
    # =========================
    def limpar(self):
        for w in self.root.winfo_children():
            w.destroy()