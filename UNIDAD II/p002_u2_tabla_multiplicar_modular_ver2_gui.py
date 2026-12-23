import tkinter as tk
from tkinter import messagebox

def mostrar_tabla():
    # Obtener el número ingresado
    val_entrada = val_campo_numero.get().strip()
    
    # Validar que sea un entero
    try:
        val_n = int(val_entrada)
    except ValueError:
        messagebox.showerror("Error", "Debes ingresar un número entero válido.")
        return
    
    # Limpiar el área de resultados
    val_texto_resultado.config(state="normal")
    val_texto_resultado.delete("1.0", tk.END)
    
    # Generar la tabla
    val_texto_resultado.insert(tk.END, f"Tabla de multiplicar del {val_n}:\n")
    val_texto_resultado.insert(tk.END, "-" * 25 + "\n")
    for val_i in range(1, 11):
        val_texto_resultado.insert(tk.END, f"{val_n} x {val_i:2} = {val_n * val_i}\n")
    
    val_texto_resultado.config(state="disabled")

def limpiar():
    val_campo_numero.delete(0, tk.END)
    val_texto_resultado.config(state="normal")
    val_texto_resultado.delete("1.0", tk.END)
    val_texto_resultado.config(state="disabled")
    val_campo_numero.focus()

# --- Ventana principal ---
val_ventana = tk.Tk()
val_ventana.title("Tabla de Multiplicar")
val_ventana.geometry("400x450")
val_ventana.resizable(False, False)

# --- Título ---
val_titulo = tk.Label(val_ventana, text="Tabla de Multiplicar", 
                  font=("Arial", 16, "bold"))
val_titulo.pack(pady=10)

# --- Marco para entrada ---
val_marco_entrada = tk.Frame(val_ventana)
val_marco_entrada.pack(pady=5)

tk.Label(val_marco_entrada, text="Número entero:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)

val_campo_numero = tk.Entry(val_marco_entrada, font=("Arial", 12), width=10, justify="center")
val_campo_numero.pack(side=tk.LEFT, padx=5)
val_campo_numero.focus()

# Permitir presionar Enter para calcular
val_campo_numero.bind("<Return>", lambda val_event: mostrar_tabla())

# --- Botones ---
val_marco_botones = tk.Frame(val_ventana)
val_marco_botones.pack(pady=10)

val_btn_calcular = tk.Button(val_marco_botones, text="Mostrar tabla", 
                         command=mostrar_tabla, 
                         font=("Arial", 11), bg="#4CAF50", fg="white", width=14)
val_btn_calcular.pack(side=tk.LEFT, padx=5)

val_btn_limpiar = tk.Button(val_marco_botones, text="Limpiar", 
                        command=limpiar,
                        font=("Arial", 11), bg="#f44336", fg="white", width=10)
val_btn_limpiar.pack(side=tk.LEFT, padx=5)

# --- Área de resultados ---
val_texto_resultado = tk.Text(val_ventana, font=("Courier", 11), width=32, height=13, 
                          state="disabled", bg="#f5f5f5")
val_texto_resultado.pack(pady=10, padx=20)

# --- Iniciar ---
val_ventana.mainloop()
