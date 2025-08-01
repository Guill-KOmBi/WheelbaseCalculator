import tkinter as tk
from tkinter import messagebox

# Estado do tema
tema_escuro = False

# Cores dos temas
cores = {
    "claro": {
        "fundo": "#fdf6e3",
        "texto": "#5e4b2c",
        "entrada": "#fffaf0",
        "botao": "#e6d3b3",
        "botao_hover": "#d9c4a5"
    },
    "escuro": {
        "fundo": "#2e2e2e",
        "texto": "#f0f0f0",
        "entrada": "#3c3c3c",
        "botao": "#555",
        "botao_hover": "#666"
    }
}

def aplicar_tema():
    tema = "escuro" if tema_escuro else "claro"
    c = cores[tema]

    janela.config(bg=c["fundo"])
    for widget in janela.winfo_children():
        if isinstance(widget, (tk.Label, tk.Button)):
            widget.config(bg=c["fundo"], fg=c["texto"])
        if isinstance(widget, tk.Entry):
            widget.config(bg=c["entrada"], fg=c["texto"], insertbackground=c["texto"])
        if isinstance(widget, tk.Button):
            widget.config(bg=c["botao"], activebackground=c["botao_hover"])

def alternar_tema():
    global tema_escuro
    tema_escuro = not tema_escuro
    aplicar_tema()

def converter_float(texto):
    """Aceita números com vírgula ou ponto"""
    return float(texto.replace(",", ".").strip())

def calcular_wheelbase():
    try:
        length = converter_float(entry_length.get())
        wheelbase = converter_float(entry_wheelbase.get())
        resultado = ((length - wheelbase) / 2) + wheelbase + 20
        label_resultado.config(text=f"Resultado: {resultado:.2f}")
    except ValueError:
        messagebox.showerror("Erro", "Insira valores numéricos válidos. Use ponto ou vírgula.")

# Janela principal
janela = tk.Tk()
janela.title("Cálculo de Wheel Base")
janela.geometry("360x300")
janela.resizable(False, False)

# Widgets
label_titulo = tk.Label(janela, text="Calculadora de Wheel Base", font=("Arial", 14, "bold"))
label_titulo.pack(pady=10)

tk.Label(janela, text="Length of the car:").pack()
entry_length = tk.Entry(janela, width=30)
entry_length.pack(pady=5)

tk.Label(janela, text="Wheel base:").pack()
entry_wheelbase = tk.Entry(janela, width=30)
entry_wheelbase.pack(pady=5)

btn_calcular = tk.Button(janela, text="Calcular", command=calcular_wheelbase)
btn_calcular.pack(pady=10)

label_resultado = tk.Label(janela, text="Resultado: ", font=("Arial", 12))
label_resultado.pack(pady=5)

btn_tema = tk.Button(janela, text="Alternar Tema", command=alternar_tema)
btn_tema.pack(pady=10)

# Aplica o tema inicial
aplicar_tema()

# Loop principal
janela.mainloop()
