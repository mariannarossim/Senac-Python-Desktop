# ============================================================
# Disciplina : Python Desktop - Tkinter
# Assunto    : Gerenciador de layout PLACE
# Arquivo    : place.py
# ============================================================

import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Exemplo: PLACE")
janela.geometry("600x400")

# Frame usando o PLACE — posicionamento por coordenadas absolutas (x, y)
frame_place = tk.Frame(janela, bg="yellow")
frame_place.pack(fill="both", expand=True)

# Label de título posicionado com coordenadas
label_place = tk.Label(frame_place, text="Usando PLACE", bg="yellow")
label_place.place(x=10, y=10)

# Criando 5 botões
btn1_place = tk.Button(frame_place, text="A")
btn2_place = tk.Button(frame_place, text="B")
btn3_place = tk.Button(frame_place, text="C")
btn4_place = tk.Button(frame_place, text="D")
btn5_place = tk.Button(frame_place, text="E")

# Posicionando cada botão com coordenadas absolutas (x, y)
btn1_place.place(x=50,  y=50)
btn2_place.place(x=150, y=100)
btn3_place.place(x=250, y=150)
btn4_place.place(x=350, y=200)
btn5_place.place(x=450, y=250)   # CORRIGIDO: estava duplicado (aparecia duas vezes)

janela.mainloop()
