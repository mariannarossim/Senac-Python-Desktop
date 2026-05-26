# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Criação de janela básica com Entry, Button e Label
# Arquivo    : janelaBasica.py
# ============================================================

import tkinter as tk

# Função chamada ao clicar no botão "Enviar"
def processar():
    nome = entrada.get()                    # Obtém o texto digitado no campo
    texto_saida = f"Olá, {nome}!"
    label.config(text=texto_saida)          # Atualiza o texto do label

# Cria a janela principal
janela = tk.Tk()
janela.title("Janela Básica")
janela.geometry("300x150")

# Campo de entrada de texto
entrada = tk.Entry(janela)
entrada.pack(pady=10)

# Botão que aciona a função processar()
botao = tk.Button(janela, text="Enviar", command=processar)
botao.pack(pady=5)

# Label que exibe o resultado
label = tk.Label(janela, text="")
label.pack(pady=5)

janela.mainloop()
