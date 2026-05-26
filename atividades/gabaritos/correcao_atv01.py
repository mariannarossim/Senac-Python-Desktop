# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Correção — Atividade 01 (Formulário de cadastro)
# Arquivo    : correcao - atv01.py
# ============================================================

import tkinter as tk

dados = []  # Lista para armazenar os registros cadastrados

def salvar():
    # Obtém os valores digitados nos campos
    nome  = entry_nome.get()
    idade = entry_idade.get()
    email = entry_email.get()

    # Validações básicas
    if nome == "":
        print("Erro: nome é obrigatório")
        return

    if idade == "":
        print("Erro: idade é obrigatória")
        return

    idade_int = int(idade)  # Converte idade para inteiro

    # Armazena o registro na lista
    dados.append({"nome": nome, "idade": idade_int, "email": email})

    # Exibe na Listbox
    lista.insert(tk.END, f"{nome} - {idade_int}")

    # Limpa os campos após salvar 
    entry_nome.delete(0, tk.END)
    entry_idade.delete(0, tk.END)
    entry_email.delete(0, tk.END)


# Cria a janela principal
janela = tk.Tk()
janela.title("Cadastro")
janela.geometry("400x320")

# ── Formulário usando GRID (um único gerenciador por container) ──────────────


tk.Label(janela, text="Nome:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_nome = tk.Entry(janela, width=25)
entry_nome.grid(row=0, column=1, padx=10, pady=5)

tk.Label(janela, text="Idade:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_idade = tk.Entry(janela, width=25)
entry_idade.grid(row=1, column=1, padx=10, pady=5)

tk.Label(janela, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_email = tk.Entry(janela, width=25)
entry_email.grid(row=2, column=1, padx=10, pady=5)

# Botão Salvar
btn = tk.Button(janela, text="Salvar", command=salvar)
btn.grid(row=3, column=0, columnspan=2, pady=10)

# Listbox para exibir os cadastros
lista = tk.Listbox(janela, width=40, height=8)
lista.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

janela.mainloop()
