import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    """Genera la tabla de multiplicar del número ingresado."""
    try:
        val_n = int(val_entry_n.get())
        val_txt_resultado.config(state=tk.NORMAL)
        val_txt_resultado.delete("1.0", tk.END)
        
        val_txt_resultado.insert(tk.END, f"--- Tabla del {val_n} ---\n")
        for val_i in range(1, 11):
            val_txt_resultado.insert(tk.END, f"{val_n} x {val_i} = {val_n * val_i}\n")
            
        val_txt_resultado.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido ")

val_ventana = tk.Tk()
val_ventana.title("Tabla de Multiplicar ")
val_ventana.geometry("325x420")
val_ventana.configure(bg="#FFF0F5")  
val_ventana.resizable(False, False)

val_lbl_titulo = tk.Label(
    val_ventana, text=" Tablas Mágicas ", 
    font=("Comic Sans MS", 16, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
val_lbl_titulo.pack(pady=12)

val_frame_input = tk.Frame(val_ventana, bg="#FFF0F5")
val_frame_input.pack(pady=5)

val_lbl_num = tk.Label(
    val_frame_input, text="Número:", 
    font=("Segoe UI", 11, "bold"), 
    bg="#FFF0F5", fg="#6B4226"
)
val_lbl_num.pack(side="left", padx=5)

val_entry_n = tk.Entry(
    val_frame_input, font=("Segoe UI", 12), 
    width=8, justify="center", bd=0, 
    relief="flat", highlightbackground="#D8BFD8", highlightthickness=2
)
val_entry_n.pack(side="left", padx=5)
val_entry_n.focus_set()

val_btn_calcular = tk.Button(
    val_ventana, text="Calcular ", 
    font=("Segoe UI", 11, "bold"), 
    bg="#D8BFD8", fg="white", 
    activebackground="#DA70D6", 
    bd=0, relief="flat", padx=10, pady=3,
    command=calcular_tabla
)
val_btn_calcular.pack(pady=10)

val_txt_resultado = tk.Text(
    val_ventana, font=("Segoe UI", 11), 
    width=26, height=12, 
    bg="#FFF8F8", fg="#6B4226", 
    bd=0, relief="flat",
    state=tk.DISABLED
)
val_txt_resultado.pack(pady=5)

val_ventana.mainloop()
