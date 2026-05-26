# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Eventos com .bind() — mouse e teclado
# Arquivo    : bind.py
# ============================================================

import tkinter as tk

# Função chamada ao clicar com o botão esquerdo do mouse
def ao_clicar(evento):
    print(f"Clicou na janela! Posição: x={evento.x}, y={evento.y}")

# Função chamada ao mover o mouse sobre a janela
def ao_mover(evento):
    print(f"Mouse em movimento: x={evento.x}, y={evento.y}")

# Função chamada ao pressionar qualquer tecla
def ao_pressionar_tecla(evento):
    print(f"Tecla pressionada: {evento.keysym}")

# Cria a janela principal
janela = tk.Tk()
janela.title("Exemplo de BIND")
janela.geometry("400x300")

# Associa eventos a funções específicas
janela.bind("<Button-1>", ao_clicar)        # Clique esquerdo do mouse
janela.bind("<Motion>", ao_mover)           # Movimento do mouse
janela.bind("<Key>", ao_pressionar_tecla)   # Qualquer tecla pressionada

janela.mainloop()
