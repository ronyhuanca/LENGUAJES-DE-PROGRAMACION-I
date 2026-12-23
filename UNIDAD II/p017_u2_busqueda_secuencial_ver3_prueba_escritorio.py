import tkinter as tk
from tkinter import messagebox


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_secuencial(val_arreglo, val_buscar):
  val_resultados_texto = ""
  val_encontrado = 0
  val_n = len(val_arreglo)

  # Cabecera y línea divisoria exacta
  val_resultados_texto += f"{'iteracion':<12} {'i':<6} {'arreglo[i]'}\n"
  val_resultados_texto += "--------------------------------------------------\n"

  for val_i in range(val_n):
    val_iteracion = val_i + 1

    if val_arreglo[val_i] == val_buscar:
      val_resultados_texto += (
          f"{val_iteracion:<12} {val_i:<6} {val_arreglo[val_i]:<12}    Si\n"
      )
      val_resultados_texto += "\nElemento encontrado:\n"
      val_resultados_texto += f"indice: {val_i}\n"
      val_resultados_texto += f"iteracion: {val_iteracion}\n"
      val_resultados_texto += f"contenido: {val_arreglo[val_i]}\n"
      val_encontrado = 1
      break
    else:
      val_resultados_texto += (
          f"{val_iteracion:<12} {val_i:<6} {val_arreglo[val_i]:<12}    No\n"
      )

  if val_encontrado == 0:
    val_resultados_texto += (
        f"\nEl numero {val_buscar} no se encuentra en el arreglo.\n"
    )

  return val_resultados_texto


# --- FUNCIÓN DE CONTROL DE LA INTERFAZ ---
def ejecutar():
  try:
    val_texto_arreglo = val_entrada_arreglo.get()
    if "," in val_texto_arreglo:
      val_arreglo = [int(val_x.strip()) for val_x in val_texto_arreglo.split(",") if val_x.strip()]
    else:
      val_arreglo = [int(val_x) for val_x in val_texto_arreglo.split() if val_x.strip()]

    if not val_arreglo:
      messagebox.showerror("Error", "El arreglo no puede estar vacio.")
      return

    val_buscar = int(val_entrada_buscar.get())
  except ValueError:
    messagebox.showerror(
        "Error", "Por favor, ingrese unicamente numeros enteros validos."
    )
    return

  val_txt_resultado.config(state=tk.NORMAL)
  val_txt_resultado.delete("1.0", tk.END)

  val_txt_resultado.insert(tk.END, f"Arreglo ingresado: {val_arreglo}\n")
  val_txt_resultado.insert(tk.END, f"Buscar: {val_buscar}\n\n")

  val_salida_tabla = buscar_secuencial(val_arreglo, val_buscar)
  val_txt_resultado.insert(tk.END, val_salida_tabla)

  val_txt_resultado.config(state=tk.DISABLED)


# --- CONFIGURACIÓN DE LA VENTANA (Estética Pastel Femenina) ---
val_root = tk.Tk()
val_root.title("Busqueda Secuencial - Prueba de Escritorio")
val_root.geometry("580x620")
val_root.config(bg="#FFF0F5")  # Fondo rosa pastel muy suave

# Título principal
val_lbl_titulo = tk.Label(
    val_root,
    text="Busqueda Secuencial",
    font=("Segoe UI", 16, "bold"),
    bg="#FFF0F5",
    fg="#8A2BE2",  # Lila elegante
)
val_lbl_titulo.pack(pady=12)

# Contenedor de entradas
val_frame_inputs = tk.Frame(
    val_root, bg="#FFE4E1", padx=15, pady=15, relief="groove", bd=2
)
val_frame_inputs.pack(pady=5, padx=20, fill="x")

val_lbl_arreglo = tk.Label(
    val_frame_inputs,
    text="Elementos del arreglo (ej: 64, 25, 12, 22, 11):",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
val_lbl_arreglo.grid(row=0, column=0, sticky="w", pady=3)

val_entrada_arreglo = tk.Entry(
    val_frame_inputs, width=32, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
val_entrada_arreglo.grid(row=1, column=0, pady=5, sticky="w")
val_entrada_arreglo.insert(0, "64, 25, 12, 22, 11")

val_lbl_buscar = tk.Label(
    val_frame_inputs,
    text="Numero que va a buscar:",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
val_lbl_buscar.grid(row=2, column=0, sticky="w", pady=(8, 3))

val_entrada_buscar = tk.Entry(
    val_frame_inputs, width=12, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
val_entrada_buscar.grid(row=3, column=0, sticky="w", pady=5)
val_entrada_buscar.insert(0, "22")

# Botón estilizado
val_btn_ejecutar = tk.Button(
    val_root,
    text="Ejecutar Busqueda",
    command=ejecutar,
    bg="#D8BFD8",  # Lila pastel
    fg="#4B0082",
    font=("Segoe UI", 11, "bold"),
    activebackground="#FFB6C1",
    relief="raised",
    padx=12,
    pady=6,
)
val_btn_ejecutar.pack(pady=12)

# Cuadro de resultados
val_txt_resultado = tk.Text(
    val_root,
    height=18,
    width=65,
    font=("Consolas", 10),
    bg="#FFFFFF",
    fg="#333333",
    state=tk.DISABLED,
)
val_txt_resultado.pack(pady=10, padx=20)

val_root.mainloop()
