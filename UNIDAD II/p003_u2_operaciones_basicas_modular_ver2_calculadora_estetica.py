import tkinter as tk
from tkinter import messagebox

def agregar_numero(val_num):
    """Agrega un dígito al campo de texto enfocado actualmente."""
    val_campo_actual = val_ventana.focus_get()
    if val_campo_actual in (val_entry1, val_entry2):
        val_campo_actual.insert(tk.END, str(val_num))

def borrar_campo():
    """Limpia el campo de texto activo o ambos si ninguno está seleccionado."""
    val_campo_actual = val_ventana.focus_get()
    if val_campo_actual in (val_entry1, val_entry2):
        val_campo_actual.delete(0, tk.END)
    else:
        val_entry1.delete(0, tk.END)
        val_entry2.delete(0, tk.END)

def calcular(val_operacion):
    """Realiza el cálculo indicado."""
    try:
        val_val1 = float(val_entry1.get())
        val_val2 = float(val_entry2.get())

        if val_operacion == '+':
            val_res = val_val1 + val_val2
        elif val_operacion == '-':
            val_res = val_val1 - val_val2
        elif val_operacion == '*':
            val_res = val_val1 * val_val2
        elif val_operacion == '/':
            if val_val2 == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero ")
                return
            val_res = val_val1 / val_val2

        if val_res.is_integer():
            val_lbl_resultado.config(text=f"Resultado: {int(val_res)}")
        else:
            val_lbl_resultado.config(text=f"Resultado: {val_res:.2f}")

    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa números en ambos campos ")

val_ventana = tk.Tk()
val_ventana.title("Calculadora Estética ")
val_ventana.geometry("360x520")
val_ventana.configure(bg="#FFF0F5")
val_ventana.resizable(False, False)

FIJO_COLOR_BOTON_NUM = "#FFE4E1"  
FIJO_COLOR_BOTON_OP = "#FADADD" 
FIJO_COLOR_TEXTO = "#6B4226"   
FIJO_COLOR_ACCENTO = "#D8BFD8"    

val_lbl_titulo = tk.Label(
    val_ventana, text=" Calculadora ", 
    font=("Comic Sans MS", 18, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
val_lbl_titulo.pack(pady=10)

val_frame_entradas = tk.Frame(val_ventana, bg="#FFF0F5")
val_frame_entradas.pack(pady=5)

tk.Label(val_frame_entradas, text="Número 1:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=0, column=0, padx=5, pady=5)
val_entry1 = tk.Entry(val_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
val_entry1.grid(row=0, column=1, padx=5, pady=5)
val_entry1.focus_set()  

tk.Label(val_frame_entradas, text="Número 2:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=1, column=0, padx=5, pady=5)
val_entry2 = tk.Entry(val_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
val_entry2.grid(row=1, column=1, padx=5, pady=5)

val_lbl_resultado = tk.Label(
    val_ventana, text="Resultado: -", 
    font=("Segoe UI", 14, "bold"), 
    bg="#FFF0F5", fg="#8B008B"
)
val_lbl_resultado.pack(pady=15)

# Teclado Numérico
val_frame_teclado = tk.Frame(val_ventana, bg="#FFF0F5")
val_frame_teclado.pack()

val_botones = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1)
]

for (val_texto, val_fila, val_col) in val_botones:
    val_btn = tk.Button(
        val_frame_teclado, text=val_texto, font=("Segoe UI", 12, "bold"),
        width=5, height=1, bg=FIJO_COLOR_BOTON_NUM, fg=FIJO_COLOR_TEXTO,
        activebackground="#FFC0CB", bd=0, relief="flat",
        command=lambda val_t=val_texto: agregar_numero(val_t)
    )
    val_btn.grid(row=val_fila, column=val_col, padx=4, pady=4)

val_btn_borrar = tk.Button(
    val_frame_teclado, text="C ", font=("Segoe UI", 11, "bold"),
    width=5, height=1, bg="#FFB6C1", fg="white",
    activebackground="#FF69B4", bd=0, relief="flat",
    command=borrar_campo
)
val_btn_borrar.grid(row=3, column=0, padx=4, pady=4)

val_btn_punto = tk.Button(
    val_frame_teclado, text=".", font=("Segoe UI", 12, "bold"),
    width=5, height=1, bg=FIJO_COLOR_BOTON_NUM, fg=FIJO_COLOR_TEXTO,
    activebackground="#FFC0CB", bd=0, relief="flat",
    command=lambda: agregar_numero('.')
)
val_btn_punto.grid(row=3, column=2, padx=4, pady=4)

val_frame_operaciones = tk.Frame(val_ventana, bg="#FFF0F5")
val_frame_operaciones.pack(pady=15)

val_ops = [('＋', '+'), ('－', '-'), ('×', '*'), ('÷', '/')]
for val_text_sym, val_symbol in val_ops:
    val_btn_op = tk.Button(
        val_frame_operaciones, text=val_text_sym, font=("Segoe UI", 14, "bold"),
        width=4, height=1, bg=FIJO_COLOR_ACCENTO, fg="white",
        activebackground="#DA70D6", bd=0, relief="flat",
        command=lambda val_s=val_symbol: calcular(val_s)
    )
    val_btn_op.pack(side="left", padx=5)

val_ventana.mainloop()
