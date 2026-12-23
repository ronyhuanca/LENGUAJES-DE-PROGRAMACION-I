import tkinter as tk
from tkinter import messagebox, scrolledtext

def mostrar_array(val_arr):
    return "[" + ", ".join(map(str, val_arr)) + "]"

def ejecutar_burbuja(val_arr_original, val_texto_salida):
    val_arr = list(val_arr_original)
    val_n = len(val_arr)
    
    val_texto_salida.insert(tk.END, f"Números almacenados en un array = {mostrar_array(val_arr)}\n\n")
    val_texto_salida.insert(tk.END, "Prueba de escritorio\n\n")
    
    val_indices_str = ", ".join([f"números [{val_i}] = {val_arr[val_i]}" for val_i in range(val_n)])
    val_texto_salida.insert(tk.END, f"Índices : {val_indices_str}\n\n")
    
    for val_i in range(val_n - 1):
        val_texto_salida.insert(tk.END, f"Pasada {val_i + 1} (i = {val_i}), j varía de 0 a {val_n - 2 - val_i}:\n\n")
        
        for val_j in range(val_n - 1 - val_i):
            val_texto_salida.insert(tk.END, f"  j = {val_j}: {val_arr[val_j]} > {val_arr[val_j + 1]}? ")
            if val_arr[val_j] > val_arr[val_j + 1]:
                val_texto_salida.insert(tk.END, "Sí. Intercambio -> ")
                val_arr[val_j], val_arr[val_j + 1] = val_arr[val_j + 1], val_arr[val_j]
                val_texto_salida.insert(tk.END, f"{mostrar_array(val_arr)}\n\n")
            else:
                val_texto_salida.insert(tk.END, "No.\n\n")
                
        val_texto_salida.insert(tk.END, f"Resultado: {mostrar_array(val_arr)}\n\n")
        
    val_texto_salida.insert(tk.END, f"Resultado final: {mostrar_array(val_arr)}\n")

def iniciar_ordenamiento(val_entry_numeros, val_texto_salida):
    val_texto_salida.delete(1.0, tk.END)
    val_entrada = val_entry_numeros.get().strip()
    if not val_entrada:
        val_arr = [64, 25, 12, 22, 11]
    else:
        try:
            val_arr = [int(val_x.strip()) for val_x in val_entrada.split(",")]
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa solo números enteros separados por comas.")
            return
            
    ejecutar_burbuja(val_arr, val_texto_salida)

def crear_interfaz():
    val_ventana = tk.Tk()
    val_ventana.title("Simulador de Ordenamiento Burbuja")
    val_ventana.geometry("750x600")  # Corregido de comas a 'x'
    
    # Paleta de colores femenina y delicada (tonos pasteles, rosados y cremas)
    FIJO_COLOR_FONDO = "#fdf6f9"
    FIJO_COLOR_CONTENEDOR = "#ffffff"
    FIJO_COLOR_BOTON = "#e8a4a4"
    FIJO_COLOR_BOTON_HOVER = "#f4c2c2"
    FIJO_COLOR_TEXTO = "#4a3b4c"
    
    val_ventana.config(bg=FIJO_COLOR_FONDO)
    
    # Título principal
    val_titulo = tk.Label(val_ventana, text="Ordenamiento Burbuja - Prueba de Escritorio", 
                      font=("Helvetica", 13, "bold"), bg=FIJO_COLOR_FONDO, fg=FIJO_COLOR_TEXTO)
    val_titulo.pack(pady=15)
    
    # Contenedor de entrada
    val_frame_input = tk.Frame(val_ventana, bg=FIJO_COLOR_FONDO)
    val_frame_input.pack(pady=5)
    
    val_lbl_inst = tk.Label(val_frame_input, text="Ingresa los números separados por comas:", 
                        font=("Helvetica", 10), bg=FIJO_COLOR_FONDO, fg=FIJO_COLOR_TEXTO)
    val_lbl_inst.pack(anchor="w", pady=2)
    
    val_entry_numeros = tk.Entry(val_frame_input, font=("Helvetica", 11), width=45, bd=2, relief="groove")
    val_entry_numeros.insert(0, "64, 25, 12, 22, 11")
    val_entry_numeros.pack(side=tk.LEFT, padx=5, pady=5)
    
    val_btn_ordenar = tk.Button(val_frame_input, text="Simular", font=("Helvetica", 10, "bold"),
                            bg=FIJO_COLOR_BOTON, fg="white", activebackground=FIJO_COLOR_BOTON_HOVER,
                            relief="raised", bd=2, padx=10, pady=2,
                            command=lambda: iniciar_ordenamiento(val_entry_numeros, val_area_texto))
    val_btn_ordenar.pack(side=tk.LEFT, padx=5, pady=5)
    
    # Área de texto desplazable para mostrar el paso a paso
    val_frame_texto = tk.Frame(val_ventana, bg=FIJO_COLOR_CONTENEDOR, bd=2, relief="groove")
    val_frame_texto.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
    
    val_area_texto = scrolledtext.ScrolledText(val_frame_texto, wrap=tk.WORD, font=("Consolas", 10), 
                                         bg="#fffefd", fg="#3a2e3b", bd=0)
    val_area_texto.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
    
    val_ventana.mainloop()

if __name__ == "__main__":
    crear_interfaz()
