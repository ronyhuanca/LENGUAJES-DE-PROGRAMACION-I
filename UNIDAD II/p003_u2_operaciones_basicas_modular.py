import tkinter as tk
from tkinter import messagebox

# --- Variables globales ---
val_primer_numero = None
val_operacion = None
val_esperando_segundo = False

def agregar_digito(val_digito):
    """Agrega un dígito al display."""
    global val_esperando_segundo
    if val_esperando_segundo:
        val_display_var.set("")
        val_esperando_segundo = False
    
    val_actual = val_display_var.get()
    if val_actual == "0":
        val_display_var.set(val_digito)
    else:
        val_display_var.set(val_actual + val_digito)

def agregar_punto():
    """Agrega el punto decimal si no existe."""
    val_actual = val_display_var.get()
    if "." not in val_actual:
        val_display_var.set(val_actual + ".")

def seleccionar_operacion(val_op):
    """Guarda el primer número y la operación elegida."""
    global val_primer_numero, val_operacion, val_esperando_segundo
    
    try:
        val_primer_numero = float(val_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    val_operacion = val_op
    val_esperando_segundo = True
    val_lbl_operacion.config(text=f"{val_primer_numero} {val_op}")

def calcular():
    """Realiza la operación y muestra el resultado."""
    global val_primer_numero, val_operacion, val_esperando_segundo
    
    if val_operacion is None or val_primer_numero is None:
        return
    
    try:
        val_segundo_numero = float(val_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    try:
        if val_operacion == "+":
            val_resultado = val_primer_numero + val_segundo_numero
        elif val_operacion == "-":
            val_resultado = val_primer_numero - val_segundo_numero
        elif val_operacion == "×":
            val_resultado = val_primer_numero * val_segundo_numero
        elif val_operacion == "÷":
            if val_segundo_numero == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero")
                limpiar()
                return
            val_resultado = val_primer_numero / val_segundo_numero
        else:
            return
    except Exception as e:
        messagebox.showerror("Error", f"Error en el cálculo: {e}")
        return
    
    # Mostrar resultado (sin .0 si es entero)
    if val_resultado == int(val_resultado):
        val_display_var.set(str(int(val_resultado)))
    else:
        val_display_var.set(str(round(val_resultado, 6)))
    
    val_lbl_operacion.config(text=f"{val_primer_numero} {val_operacion} {val_segundo_numero} =")
    
    # Reiniciar para la siguiente operación
    val_primer_numero = None
    val_operacion = None
    val_esperando_segundo = False

def limpiar():
    """Reinicia todo."""
    global val_primer_numero, val_operacion, val_esperando_segundo
    val_display_var.set("0")
    val_lbl_operacion.config(text="")
    val_primer_numero = None
    val_operacion = None
    val_esperando_segundo = False

def borrar_ultimo():
    """Borra el último dígito."""
    val_actual = val_display_var.get()
    if len(val_actual) > 1:
        val_display_var.set(val_actual[:-1])
    else:
        val_display_var.set("0")

def cambiar_signo():
    """Cambia el signo del número actual."""
    val_actual = val_display_var.get()
    if val_actual and val_actual != "0":
        if val_actual.startswith("-"):
            val_display_var.set(val_actual[1:])
        else:
            val_display_var.set("-" + val_actual)

# --- Ventana principal ---
val_ventana = tk.Tk()
val_ventana.title("Calculadora")
val_ventana.geometry("340x480")
val_ventana.resizable(False, False)
val_ventana.configure(bg="#2c3e50")

# --- Variables ---
val_display_var = tk.StringVar(value="0")

# --- Display ---
val_marco_display = tk.Frame(val_ventana, bg="#2c3e50")
val_marco_display.pack(pady=15, padx=15, fill="x")

val_lbl_operacion = tk.Label(val_marco_display, text="", font=("Arial", 11), 
                          bg="#2c3e50", fg="#bdc3c7", anchor="e")
val_lbl_operacion.pack(fill="x")

val_lbl_display = tk.Label(val_marco_display, textvariable=val_display_var, 
                        font=("Arial", 28, "bold"), 
                        bg="white", fg="#2c3e50", anchor="e", 
                        padx=10, pady=10, relief="sunken", bd=2)
val_lbl_display.pack(fill="x")

# --- Marco de botones ---
val_marco_botones = tk.Frame(val_ventana, bg="#2c3e50")
val_marco_botones.pack(padx=15, pady=10, fill="both", expand=True)

# Estilos de botones
val_estilo_numero = {"font": ("Arial", 16, "bold"), "bg": "#ecf0f1", "fg": "#2c3e50",
                 "activebackground": "#bdc3c7", "relief": "raised", "bd": 1}
val_estilo_operacion = {"font": ("Arial", 16, "bold"), "bg": "#3498db", "fg": "white",
                    "activebackground": "#2980b9", "relief": "raised", "bd": 1}
val_estilo_igual = {"font": ("Arial", 16, "bold"), "bg": "#27ae60", "fg": "white",
                "activebackground": "#229954", "relief": "raised", "bd": 1}
val_estilo_limpiar = {"font": ("Arial", 16, "bold"), "bg": "#e74c3c", "fg": "white",
                  "activebackground": "#c0392b", "relief": "raised", "bd": 1}

# --- Fila 0: C, ⌫, +/-, ÷ ---
tk.Button(val_marco_botones, text="C", command=limpiar, 
          **val_estilo_limpiar).grid(row=0, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="⌫", command=borrar_ultimo, 
          **val_estilo_operacion).grid(row=0, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="+/-", command=cambiar_signo, 
          **val_estilo_operacion).grid(row=0, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="÷", command=lambda: seleccionar_operacion("÷"), 
          **val_estilo_operacion).grid(row=0, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 1: 7, 8, 9, × ---
tk.Button(val_marco_botones, text="7", command=lambda: agregar_digito("7"), 
          **val_estilo_numero).grid(row=1, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="8", command=lambda: agregar_digito("8"), 
          **val_estilo_numero).grid(row=1, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="9", command=lambda: agregar_digito("9"), 
          **val_estilo_numero).grid(row=1, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="×", command=lambda: seleccionar_operacion("×"), 
          **val_estilo_operacion).grid(row=1, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 2: 4, 5, 6, - ---
tk.Button(val_marco_botones, text="4", command=lambda: agregar_digito("4"), 
          **val_estilo_numero).grid(row=2, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="5", command=lambda: agregar_digito("5"), 
          **val_estilo_numero).grid(row=2, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="6", command=lambda: agregar_digito("6"), 
          **val_estilo_numero).grid(row=2, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="-", command=lambda: seleccionar_operacion("-"), 
          **val_estilo_operacion).grid(row=2, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 3: 1, 2, 3, + ---
tk.Button(val_marco_botones, text="1", command=lambda: agregar_digito("1"), 
          **val_estilo_numero).grid(row=3, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="2", command=lambda: agregar_digito("2"), 
          **val_estilo_numero).grid(row=3, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="3", command=lambda: agregar_digito("3"), 
          **val_estilo_numero).grid(row=3, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="+", command=lambda: seleccionar_operacion("+"), 
          **val_estilo_operacion).grid(row=3, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 4: 0, ., = ---
tk.Button(val_marco_botones, text="0", command=lambda: agregar_digito("0"), 
          **val_estilo_numero).grid(row=4, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text=".", command=agregar_punto, 
          **val_estilo_numero).grid(row=4, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(val_marco_botones, text="=", command=calcular, 
          **val_estilo_igual).grid(row=4, column=2, columnspan=2, sticky="nsew", padx=3, pady=3)

# --- Configurar grid para que se expanda ---
for val_i in range(4):
    val_marco_botones.columnconfigure(val_i, weight=1)
for val_i in range(5):
    val_marco_botones.rowconfigure(val_i, weight=1)

# --- Iniciar aplicación ---
val_ventana.mainloop()
