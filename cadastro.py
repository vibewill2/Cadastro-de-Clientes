#!/usr/bin/env python3
import tkinter as tk
from tkinter import simpledialog, messagebox
import json
import os

ARQUIVO_CLIENTES = "clientes.json"

# ---------------- Funções de dados ----------------
def carregar_clientes():
    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r") as f:
            return json.load(f)
    return []

def salvar_clientes(clientes):
    with open(ARQUIVO_CLIENTES, "w") as f:
        json.dump(clientes, f, indent=4)

# ---------------- Funções da interface ----------------
def atualizar_lista():
    listbox.delete(0, tk.END)
    clientes = carregar_clientes()
    for i, c in enumerate(clientes, start=1):
        listbox.insert(tk.END, f"{i}. {c['nome']}")

def abrir_cadastro():
    cadastro = tk.Toplevel(root)
    cadastro.title("Cadastro de Clientes")
    cadastro.geometry("300x250")
    cadastro.resizable(False, False)
    cadastro.configure(bg="#2E3F4F")

    tk.Label(cadastro, text="Nome:", bg="#2E3F4F", fg="white").pack(pady=(10,0))
    entry_nome = tk.Entry(cadastro, width=30)
    entry_nome.pack()

    tk.Label(cadastro, text="Email:", bg="#2E3F4F", fg="white").pack(pady=(10,0))
    entry_email = tk.Entry(cadastro, width=30)
    entry_email.pack()

    tk.Label(cadastro, text="Telefone:", bg="#2E3F4F", fg="white").pack(pady=(10,0))
    entry_telefone = tk.Entry(cadastro, width=30)
    entry_telefone.pack()

    def salvar():
        nome = entry_nome.get()
        email = entry_email.get()
        telefone = entry_telefone.get()
        if nome and email and telefone:
            clientes = carregar_clientes()
            clientes.append({"nome": nome, "email": email, "telefone": telefone})
            salvar_clientes(clientes)
            messagebox.showinfo("Cadastro", f"Cliente {nome} cadastrado com sucesso!")
            atualizar_lista()
            cadastro.destroy()
        else:
            messagebox.showwarning("Erro", "Preencha todos os campos!")

    tk.Button(cadastro, text="Salvar", width=15, command=salvar, bg="#4CAF50", fg="white").pack(pady=20)

def mostrar_detalhes():
    try:
        index = listbox.curselection()[0]
    except IndexError:
        messagebox.showwarning("Detalhes", "Selecione um cliente.")
        return
    clientes = carregar_clientes()
    c = clientes[index]
    messagebox.showinfo("Detalhes do Cliente", f"Nome: {c['nome']}\nEmail: {c['email']}\nTelefone: {c['telefone']}")

def editar_cliente():
    try:
        index = listbox.curselection()[0]
    except IndexError:
        messagebox.showwarning("Editar", "Selecione um cliente.")
        return
    clientes = carregar_clientes()
    c = clientes[index]

    nome = simpledialog.askstring("Editar Cliente", "Nome:", initialvalue=c["nome"])
    email = simpledialog.askstring("Editar Cliente", "Email:", initialvalue=c["email"])
    telefone = simpledialog.askstring("Editar Cliente", "Telefone:", initialvalue=c["telefone"])

    if nome and email and telefone:
        clientes[index] = {"nome": nome, "email": email, "telefone": telefone}
        salvar_clientes(clientes)
        atualizar_lista()
        messagebox.showinfo("Editar", "Cliente atualizado com sucesso!")

def excluir_cliente():
    try:
        index = listbox.curselection()[0]
    except IndexError:
        messagebox.showwarning("Excluir", "Selecione um cliente.")
        return
    clientes = carregar_clientes()
    c = clientes.pop(index)
    salvar_clientes(clientes)
    atualizar_lista()
    messagebox.showinfo("Excluir", f"Cliente {c['nome']} excluído com sucesso!")

def pesquisar_cliente():
    termo = simpledialog.askstring("Pesquisar Cliente", "Digite o nome do cliente:")
    if not termo:
        return
    clientes = carregar_clientes()
    resultados = [c for c in clientes if termo.lower() in c["nome"].lower()]
    if not resultados:
        messagebox.showinfo("Pesquisar", f"Nenhum cliente encontrado com '{termo}'")
    else:
        info = ""
        for i, c in enumerate(resultados, start=1):
            info += f"{i}. {c['nome']} - {c['email']} - {c['telefone']}\n"
        messagebox.showinfo(f"Resultados da pesquisa: {termo}", info)

def sair_action():
    root.destroy()

# ---------------- Janela principal ----------------
root = tk.Tk()
root.title("Gerenciador de Clientes")
root.geometry("400x420")
root.resizable(False, False)

# Centralizar janela
root.update_idletasks()
largura = 400
altura = 420
x = (root.winfo_screenwidth() // 2) - (largura // 2)
y = (root.winfo_screenheight() // 2) - (altura // 2)
root.geometry(f"{largura}x{altura}+{x}+{y}")

root.configure(bg="#1E2A38")
fonte_botao = ("Arial", 11, "bold")

# Frame para botões
frame_botoes = tk.Frame(root, bg="#1E2A38")
frame_botoes.pack(pady=5)

tk.Button(frame_botoes, text="Enter (Cadastrar Cliente)", width=25, command=abrir_cadastro, bg="#4CAF50", fg="white", font=fonte_botao).pack(pady=2)
tk.Button(frame_botoes, text="Pesquisar Cliente", width=25, command=pesquisar_cliente, bg="#9C27B0", fg="white", font=fonte_botao).pack(pady=2)

# Listbox
listbox = tk.Listbox(root, width=40, height=12, font=("Arial", 10))
listbox.pack(pady=10)

# Frame inferior para ações
frame_acoes = tk.Frame(root, bg="#1E2A38")
frame_acoes.pack(pady=5)

tk.Button(frame_acoes, text="Mostrar Detalhes", width=18, command=mostrar_detalhes, bg="#2196F3", fg="white", font=fonte_botao).grid(row=0, column=0, padx=5, pady=2)
tk.Button(frame_acoes, text="Editar Cliente", width=18, command=editar_cliente, bg="#FF9800", fg="white", font=fonte_botao).grid(row=0, column=1, padx=5, pady=2)
tk.Button(frame_acoes, text="Excluir Cliente", width=18, command=excluir_cliente, bg="#F44336", fg="white", font=fonte_botao).grid(row=1, column=0, padx=5, pady=2)
tk.Button(frame_acoes, text="Sair", width=18, command=sair_action, bg="#9E9E9E", fg="white", font=fonte_botao).grid(row=1, column=1, padx=5, pady=2)

atualizar_lista()
root.mainloop()
