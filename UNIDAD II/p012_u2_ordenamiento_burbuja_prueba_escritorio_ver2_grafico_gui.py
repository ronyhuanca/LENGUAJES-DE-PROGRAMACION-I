import tkinter as tk
from tkinter import messagebox

FIJO_NUMEROS_INICIALES = "64 25 12 22 11"

# ---------------------------------------------------------------
# PALETA DE COLORES (rosa / celeste / morado)
# ---------------------------------------------------------------
FIJO_FONDO        = "#f7f0fb"   # lila muy claro
FIJO_TITULO       = "#6a1b9a"   # morado
FIJO_BARRA_NORMAL = "#8e44ad"   # morado medio
FIJO_BARRA_COMP   = "#4fc3f7"   # celeste
FIJO_BARRA_INTER  = "#ec407a"   # rosa
FIJO_BOTON        = "#8e44ad"   # morado
FIJO_BOTON_TXT    = "white"
FIJO_RESULTADO    = "#c2185b"   # rosa oscuro
FIJO_FINAL        = "#7b1fa2"   # morado
FIJO_TEXTO_NORMAL = "#6a1b9a"
FIJO_TEXTO_ROJO   = "#ec407a"   # rosa (antes rojo)

# ---------------------------------------------------------------
# FUNCIONES DEL ALGORITMO
# ---------------------------------------------------------------
def formato(val_arreglo):
    return "[" + ", ".join(str(val_x) for val_x in val_arreglo) + "]"


def intercambiar(val_arreglo, val_a, val_b):
    val_aux = val_arreglo[val_a]
    val_arreglo[val_a] = val_arreglo[val_b]
    val_arreglo[val_b] = val_aux


def ordenar_burbuja_con_eventos(val_numeros):
    val_arreglo = val_numeros[:]
    val_n = len(val_arreglo)
    val_pasos = []
    val_eventos = []

    val_pasos.append(("titulo", "Metodo de Ordenacion Burbuja"))
    val_pasos.append(("normal", "Ejemplo: Numeros = " + formato(val_arreglo)))
    val_pasos.append(("normal", ""))
    val_pasos.append(("rojo", "Prueba de escritorio:"))
    for val_k in range(val_n):
        val_pasos.append(("normal", f"   Numeros[{val_k}] = {val_arreglo[val_k]}"))

    for val_i in range(val_n - 1):
        val_pasos.append(("normal", ""))
        val_pasos.append(("rojo", f"Pasada {val_i + 1}: (Cuando i={val_i})  j varia 0 a {val_n - 2 - val_i}"))
        val_eventos.append({"tipo": "pasada", "arreglo": val_arreglo[:]})

        for val_j in range(val_n - 1 - val_i):
            val_comparacion = f"   j={val_j}: {val_arreglo[val_j]}>{val_arreglo[val_j + 1]}?"
            val_eventos.append({"tipo": "comparar", "i": val_j, "j": val_j + 1, "arreglo": val_arreglo[:]})
            if val_arreglo[val_j] > val_arreglo[val_j + 1]:
                intercambiar(val_arreglo, val_j, val_j + 1)
                val_pasos.append(("normal", f"{val_comparacion} Si, intercambio  <->  {formato(val_arreglo)}"))
                val_eventos.append({"tipo": "intercambio", "i": val_j, "j": val_j + 1, "arreglo": val_arreglo[:]})
            else:
                val_pasos.append(("normal", f"{val_comparacion} No"))

        val_pasos.append(("resultado", f"   Resultado: {formato(val_arreglo)}"))

    val_pasos.append(("normal", ""))
    val_pasos.append(("final", f"Resultado final: {formato(val_arreglo)}"))
    val_eventos.append({"tipo": "fin", "arreglo": val_arreglo[:]})
    return val_arreglo, val_pasos, val_eventos


def leer_numeros(val_texto):
    val_partes = val_texto.replace(",", " ").split()
    if len(val_partes) < 2:
        raise ValueError("Ingresa al menos 2 numeros.")
    return [int(val_p) for val_p in val_partes]


# ---------------------------------------------------------------
# INTERFAZ
# ---------------------------------------------------------------
def mostrar_pasos(val_salida, val_pasos):
    val_salida.config(state="normal")
    val_salida.delete("1.0", tk.END)
    for val_etiqueta, val_texto in val_pasos:
        val_salida.insert(tk.END, val_texto + "\n", val_etiqueta)
    val_salida.config(state="disabled")


class AnimadorBarras:
    def __init__(self, val_canvas):
        self.canvas = val_canvas
        self.arreglo = []
        self.barras = []
        self.animando = False

    def dibujar(self, val_arreglo, resaltar=None, intercambio=None):
        self.canvas.delete("all")
        self.arreglo = val_arreglo[:]
        self.barras = []
        val_ancho_total = int(self.canvas.winfo_width()) or 640
        val_alto_total = int(self.canvas.winfo_height()) or 260
        val_margen = 20
        if not val_arreglo:
            return
        val_max_val = max(val_arreglo) or 1
        val_n = len(val_arreglo)
        val_espacio = (val_ancho_total - 2 * val_margen) / val_n
        val_ancho_barra = min(val_espacio * 0.7, 70)

        for val_idx, val_valor in enumerate(val_arreglo):
            val_alto = (val_valor / val_max_val) * (val_alto_total - 60)
            val_x0 = val_margen + val_idx * val_espacio + (val_espacio - val_ancho_barra) / 2
            val_x1 = val_x0 + val_ancho_barra
            val_y1 = val_alto_total - 30
            val_y0 = val_y1 - val_alto

            val_color = FIJO_BARRA_NORMAL
            if resaltar and val_idx in resaltar:
                val_color = FIJO_BARRA_COMP
            if intercambio and val_idx in intercambio:
                val_color = FIJO_BARRA_INTER

            val_rect = self.canvas.create_rectangle(val_x0, val_y0, val_x1, val_y1, fill=val_color, outline="")
            val_texto = self.canvas.create_text((val_x0 + val_x1) / 2, val_y0 - 12,
                                            text=str(val_valor),
                                            font=("Segoe UI", 10, "bold"),
                                            fill=FIJO_TEXTO_NORMAL)
            self.barras.append((val_rect, val_texto))

    def animar_eventos(self, val_eventos, val_al_terminar=None):
        self.animando = True
        val_indice = [0]

        def paso():
            if val_indice[0] >= len(val_eventos):
                self.animando = False
                if val_al_terminar:
                    val_al_terminar()
                return
            val_ev = val_eventos[val_indice[0]]
            val_indice[0] += 1

            if val_ev["tipo"] == "comparar":
                self.dibujar(val_ev["arreglo"], resaltar=(val_ev["i"], val_ev["j"]))
                val_delay = 300
            elif val_ev["tipo"] == "intercambio":
                self.dibujar(val_ev["arreglo"], intercambio=(val_ev["i"], val_ev["j"]))
                val_delay = 500
            elif val_ev["tipo"] == "pasada":
                self.dibujar(val_ev["arreglo"])
                val_delay = 250
            else:
                self.dibujar(val_ev["arreglo"])
                val_delay = 300

            self.canvas.after(val_delay, paso)

        paso()


# ---------------------------------------------------------------
# ACCIONES
# ---------------------------------------------------------------
def accion_ordenar(val_entrada, val_salida, val_lbl_resultado, val_animador):
    try:
        val_numeros = leer_numeros(val_entrada.get())
    except ValueError as error:
        messagebox.showerror("Dato invalido", f"Revisa los numeros ingresados.\n{error}")
        return
    if val_animador.animando:
        return
    val_ordenado, val_pasos, val_eventos = ordenar_burbuja_con_eventos(val_numeros)
    mostrar_pasos(val_salida, val_pasos)
    val_lbl_resultado.config(text="Ordenado: " + formato(val_ordenado))
    val_animador.dibujar(val_numeros)
    val_animador.animar_eventos(val_eventos)


def accion_limpiar(val_entrada, val_salida, val_lbl_resultado, val_animador):
    val_entrada.delete(0, tk.END)
    val_entrada.insert(0, FIJO_NUMEROS_INICIALES)
    val_salida.config(state="normal")
    val_salida.delete("1.0", tk.END)
    val_salida.config(state="disabled")
    val_lbl_resultado.config(text="")
    try:
        val_animador.dibujar(leer_numeros(FIJO_NUMEROS_INICIALES))
    except Exception:
        val_animador.canvas.delete("all")


def crear_interfaz():
    val_ventana = tk.Tk()
    val_ventana.title("Metodo de Ordenacion Burbuja")
    val_ventana.geometry("720x820")
    val_ventana.configure(bg=FIJO_FONDO)

    tk.Label(val_ventana, text="Metodo de Ordenacion Burbuja",
             font=("Segoe UI", 18, "bold"), fg=FIJO_TITULO, bg=FIJO_FONDO).pack(pady=(15, 5))

    val_marco = tk.Frame(val_ventana, bg=FIJO_FONDO)
    val_marco.pack(pady=5)
    tk.Label(val_marco, text="Numeros (separados por espacio):",
             font=("Segoe UI", 11), fg=FIJO_TITULO, bg=FIJO_FONDO).grid(row=0, column=0, padx=5)
    val_entrada = tk.Entry(val_marco, font=("Segoe UI", 12), width=28, justify="center",
                       fg=FIJO_TITULO, highlightbackground="#ce93d8", highlightcolor=FIJO_BARRA_INTER)
    val_entrada.insert(0, FIJO_NUMEROS_INICIALES)
    val_entrada.grid(row=0, column=1, padx=5)

    val_marco_botones = tk.Frame(val_ventana, bg=FIJO_FONDO)
    val_marco_botones.pack(pady=8)

    val_lbl_resultado = tk.Label(val_ventana, text="", font=("Segoe UI", 13, "bold"),
                             fg=FIJO_RESULTADO, bg=FIJO_FONDO)

    # Canvas de barras
    val_marco_barras = tk.Frame(val_ventana, bg="white", bd=1, relief="solid")
    val_marco_barras.pack(fill="x", padx=15, pady=(5, 10))
    val_canvas = tk.Canvas(val_marco_barras, bg="white", height=260, highlightthickness=0)
    val_canvas.pack(fill="both", expand=True)
    val_animador = AnimadorBarras(val_canvas)

    # Cuadro de texto
    val_marco_texto = tk.Frame(val_ventana)
    val_marco_texto.pack(fill="both", expand=True, padx=15, pady=5)
    val_barra = tk.Scrollbar(val_marco_texto)
    val_barra.pack(side="right", fill="y")
    val_salida = tk.Text(val_marco_texto, font=("Consolas", 11), bg="white",
                     yscrollcommand=val_barra.set, state="disabled", wrap="none")
    val_salida.pack(side="left", fill="both", expand=True)
    val_barra.config(command=val_salida.yview)

    val_salida.tag_config("titulo", foreground=FIJO_TITULO,      font=("Consolas", 13, "bold"))
    val_salida.tag_config("rojo",   foreground=FIJO_TEXTO_ROJO,  font=("Consolas", 11, "bold"))
    val_salida.tag_config("normal", foreground=FIJO_TEXTO_NORMAL)
    val_salida.tag_config("resultado", foreground="#4a148c", font=("Consolas", 11, "bold"))
    val_salida.tag_config("final",  foreground=FIJO_FINAL,       font=("Consolas", 12, "bold"))

    tk.Button(val_marco_botones, text="Ordenar", font=("Segoe UI", 11, "bold"),
              bg=FIJO_BOTON, fg=FIJO_BOTON_TXT, activebackground=FIJO_BARRA_INTER,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_ordenar(val_entrada, val_salida, val_lbl_resultado, val_animador)).pack(side="left", padx=6)
    tk.Button(val_marco_botones, text="Limpiar", font=("Segoe UI", 11),
              bg="#ce93d8", fg=FIJO_TITULO, activebackground=FIJO_BARRA_COMP,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_limpiar(val_entrada, val_salida, val_lbl_resultado, val_animador)).pack(side="left", padx=6)

    val_lbl_resultado.pack(pady=8)

    val_ventana.update_idletasks()
    try:
        val_animador.dibujar(leer_numeros(FIJO_NUMEROS_INICIALES))
    except Exception:
        pass

    return val_ventana


def main():
    val_ventana = crear_interfaz()
    val_ventana.mainloop()


if __name__ == "__main__":
    main()
