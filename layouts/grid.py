# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Gerenciador de layout GRID
# Arquivo    : grid.py
# ============================================================

import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Exemplo: GRID")
janela.geometry("600x400")

# Frame usando o GRID — posiciona elementos em linhas e colunas
frame_grid = tk.Frame(janela, bg="lightgreen")
frame_grid.pack(fill="both", expand=True)

# Label de título — ocupa 3 colunas (columnspan=3)
label_grid = tk.Label(frame_grid, text="Usando o GRID", bg="lightgreen")
label_grid.grid(row=0, column=0, columnspan=3, pady=10)

# Criando 4 botões
btn1_grid = tk.Button(frame_grid, text="1")
btn2_grid = tk.Button(frame_grid, text="2")
btn3_grid = tk.Button(frame_grid, text="3")
btn4_grid = tk.Button(frame_grid, text="4")

# Posicionando os botões na linha 1, colunas 0 a 3
btn1_grid.grid(row=1, column=0, padx=5, pady=5)
btn2_grid.grid(row=1, column=1, padx=5, pady=5)
btn3_grid.grid(row=1, column=2, padx=5, pady=5)
btn4_grid.grid(row=1, column=3, padx=5, pady=5)   # CORRIGIDO: era column=8

janela.mainloop()
