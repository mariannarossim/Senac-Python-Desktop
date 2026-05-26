# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Gerenciador de layout PACK
# Arquivo    : pack.py
# ============================================================

import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Exemplo: PACK")
janela.geometry("600x400")

# Frame usando o PACK — empilha os elementos verticalmente por padrão
frame_pack = tk.Frame(janela, bg="blue")
frame_pack.pack(fill="both", expand=True)   # Ocupa todo o espaço disponível

# Label de título dentro do frame
label_pack = tk.Label(frame_pack, text="Usando PACK", bg="blue", fg="white")
label_pack.pack(pady=10)

# Criando 3 botões dentro do frame
btn1_pack = tk.Button(frame_pack, text="Botão 01")
btn2_pack = tk.Button(frame_pack, text="Botão 02")
btn3_pack = tk.Button(frame_pack, text="Botão 03")

# Posicionando os botões com espaçamento vertical (pady)
btn1_pack.pack(pady=30)
btn2_pack.pack(pady=25)
btn3_pack.pack(pady=50)

janela.mainloop()
