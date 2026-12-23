import tkinter as tk
from tkinter import messagebox

# ---------- Colores ----------
FIJO_COLOR_NORMAL = "#4A90D9"
FIJO_COLOR_COMPARA = "#F5C518"
FIJO_COLOR_INTERCAMBIO = "#E74C3C"
FIJO_COLOR_ORDENADO = "#2ECC71"

# ---------- Estado global de la simulación ----------
val_estado = {
    "pasos": [],
    "indice": -1,
    "auto": False,
    "after_id": None,
}

val_widgets = {}


# =====================================================
#  LÓGICA: genera todos los pasos de la prueba de escritorio
# =====================================================
def arreglo_a_texto(val_arr):
    return " ".join(str(val_x) for val_x in val_arr)


def generar_pasos(val_datos):
    """Ejecuta burbuja y guarda cada paso para poder simularlo."""
    val_arr = list(val_datos)
    val_n = len(val_arr)
    val_pasos = []
    val_ordenados = set()
    val_total_intercambios = 0

    val_pasos.append({
        "arr": val_arr[:], "comp": (), "ordenados": set(), "color": FIJO_COLOR_NORMAL,
        "texto": f"Arreglo original: {arreglo_a_texto(val_arr)}\n",
    })

    for val_i in range(val_n - 1):
        val_pasos.append({
            "arr": val_arr[:], "comp": (), "ordenados": set(val_ordenados),
            "color": FIJO_COLOR_NORMAL,
            "texto": f"PASADA {val_i + 1}: i = {val_i}",
        })
        val_hubo_intercambio = False
        val_paso = 1

        for val_j in range(val_n - 1 - val_i):
            val_a, val_b = val_arr[val_j], val_arr[val_j + 1]
            if val_a > val_b:
                val_pasos.append({
                    "arr": val_arr[:], "comp": (val_j, val_j + 1), "ordenados": set(val_ordenados),
                    "color": FIJO_COLOR_COMPARA,
                    "texto": f"  Paso {val_paso}: j = {val_j} -> {val_a} > {val_b} (verdadero) -> intercambiar",
                })
                val_arr[val_j], val_arr[val_j + 1] = val_arr[val_j + 1], val_arr[val_j]
                val_total_intercambios += 1
                val_hubo_intercambio = True
                val_pasos.append({
                    "arr": val_arr[:], "comp": (val_j, val_j + 1), "ordenados": set(val_ordenados),
                    "color": FIJO_COLOR_INTERCAMBIO,
                    "texto": f"          arr[{val_j}] <-> arr[{val_j + 1}] -> {arreglo_a_texto(val_arr)}",
                })
            else:
                val_pasos.append({
                    "arr": val_arr[:], "comp": (val_j, val_j + 1), "ordenados": set(val_ordenados),
                    "color": FIJO_COLOR_COMPARA,
                    "texto": f"  Paso {val_paso}: j = {val_j} -> {val_a} > {val_b} (falso) -> no intercambia",
                })
            val_paso += 1

        val_ordenados.add(val_n - 1 - val_i)
        if not val_hubo_intercambio:
            val_ordenados = set(range(val_n))
        val_pasos.append({
            "arr": val_arr[:], "comp": (), "ordenados": set(val_ordenados),
            "color": FIJO_COLOR_NORMAL,
            "texto": f"  Resultado: {arreglo_a_texto(val_arr)}\n",
        })
        if not val_hubo_intercambio:
            val_pasos.append({
                "arr": val_arr[:], "comp": (), "ordenados": set(val_ordenados),
                "color": FIJO_COLOR_NORMAL,
                "texto": "  No hubo intercambios -> el arreglo ya está ordenado\n",
            })
            break

    val_pasos.append({
        "arr": val_arr[:], "comp": (), "ordenados": set(range(val_n)), "color": FIJO_COLOR_NORMAL,
        "texto": f"Total de intercambios: {val_total_intercambios}\n\n"
                 f"Arreglo ordenado: {arreglo_a_texto(val_arr)}",
    })
    return val_pasos


# =====================================================
#  DIBUJO: columnas verticales
# =====================================================
def dibujar_columnas(val_arr, val_comp, val_ordenados, val_color_comp):
    val_canvas = val_widgets["canvas"]
    val_canvas.delete("all")
    val_n = len(val_arr)
    if val_n == 0:
        return

    val_ancho = int(val_canvas["width"])
    val_alto = int(val_canvas["height"])
    val_margen = 30
    val_base = val_alto - 40
    val_max_alto = val_alto - 100
    val_maximo = max(val_arr)
    val_espacio = (val_ancho - 2 * val_margen) / val_n
    val_ancho_col = val_espacio * 0.7

    for val_k, val_valor in enumerate(val_arr):
        val_x0 = val_margen + val_k * val_espacio + (val_espacio - val_ancho_col) / 2
        val_x1 = val_x0 + val_ancho_col
        val_altura = (val_valor / val_maximo) * val_max_alto if val_maximo > 0 else 0
        val_y0 = val_base - val_altura

        if val_k in val_comp:
            val_color = val_color_comp
        elif val_k in val_ordenados:
            val_color = FIJO_COLOR_ORDENADO
        else:
            val_color = FIJO_COLOR_NORMAL

        val_canvas.create_rectangle(val_x0, val_y0, val_x1, val_base, fill=val_color, outline="black", width=2)
        val_canvas.create_text((val_x0 + val_x1) / 2, val_y0 - 12, text=str(val_valor),
                           font=("Arial", 14, "bold"))
        val_canvas.create_text((val_x0 + val_x1) / 2, val_base + 15, text=f"arr[{val_k}]",
                           font=("Arial", 10))
    val_canvas.create_line(val_margen - 10, val_base, val_ancho - val_margen + 10, val_base, width=2)


def mostrar_paso(val_i):
    val_paso = val_estado["pasos"][val_i]
    dibujar_columnas(val_paso["arr"], val_paso["comp"], val_paso["ordenados"], val_paso["color"])

    val_log = val_widgets["log"]
    val_log.config(state="normal")
    val_log.insert("end", val_paso["texto"] + "\n")
    val_log.see("end")
    val_log.config(state="disabled")

    val_widgets["estado"].config(text=f"Paso {val_i} de {len(val_estado['pasos']) - 1}")


# =====================================================
#  CONTROLES
# =====================================================
def leer_datos():
    val_texto = val_widgets["entrada"].get().replace(",", " ").split()
    try:
        val_datos = [int(val_x) for val_x in val_texto]
    except ValueError:
        messagebox.showerror("Error", "Escribe solo números enteros separados por espacios.")
        return None
    if len(val_datos) < 2:
        messagebox.showerror("Error", "Escribe al menos 2 números.")
        return None
    if min(val_datos) < 0:
        messagebox.showerror("Error", "Usa números enteros positivos.")
        return None
    if len(val_datos) > 15:
        messagebox.showerror("Error", "Máximo 15 números.")
        return None
    return val_datos


def pausar_auto():
    if val_estado["after_id"] is not None:
        val_widgets["ventana"].after_cancel(val_estado["after_id"])
        val_estado["after_id"] = None
    val_estado["auto"] = False
    val_widgets["btn_auto"].config(text="Automático")


def limpiar_log():
    val_widgets["log"].config(state="normal")
    val_widgets["log"].delete("1.0", "end")
    val_widgets["log"].config(state="disabled")


def iniciar():
    """Lee los datos, genera los pasos y muestra el estado inicial."""
    pausar_auto()
    val_datos = leer_datos()
    if val_datos is None:
        return
    val_estado["pasos"] = generar_pasos(val_datos)
    val_estado["indice"] = 0
    limpiar_log()
    mostrar_paso(0)


def siguiente():
    if not val_estado["pasos"]:
        iniciar()
        return
    if val_estado["indice"] < len(val_estado["pasos"]) - 1:
        val_estado["indice"] += 1
        mostrar_paso(val_estado["indice"])
    else:
        pausar_auto()


def ciclo_auto():
    if not val_estado["auto"]:
        return
    if val_estado["indice"] >= len(val_estado["pasos"]) - 1:
        pausar_auto()
        return
    siguiente()
    val_retraso = val_widgets["velocidad"].get()
    val_estado["after_id"] = val_widgets["ventana"].after(val_retraso, ciclo_auto)


def alternar_auto():
    if val_estado["auto"]:
        pausar_auto()
        return
    if not val_estado["pasos"]:
        iniciar()
        if not val_estado["pasos"]:
            return
    val_estado["auto"] = True
    val_widgets["btn_auto"].config(text="Pausar")
    ciclo_auto()


# =====================================================
#  INTERFAZ
# =====================================================
def crear_interfaz():
    val_ventana = tk.Tk()
    val_ventana.title("Ordenación Burbuja - Prueba de escritorio")
    val_widgets["ventana"] = val_ventana

    # Barra superior
    val_barra = tk.Frame(val_ventana)
    val_barra.pack(pady=8)

    tk.Label(val_barra, text="Datos:").pack(side="left")
    val_entrada = tk.Entry(val_barra, width=30)
    val_entrada.insert(0, "64 25 12 22 11")
    val_entrada.pack(side="left", padx=5)
    val_widgets["entrada"] = val_entrada

    tk.Button(val_barra, text="Iniciar / Reiniciar", command=iniciar).pack(side="left", padx=3)
    tk.Button(val_barra, text="Siguiente paso", command=siguiente).pack(side="left", padx=3)
    val_btn_auto = tk.Button(val_barra, text="Automático", command=alternar_auto)
    val_btn_auto.pack(side="left", padx=3)
    val_widgets["btn_auto"] = val_btn_auto

    # Velocidad
    val_vel = tk.Frame(val_ventana)
    val_vel.pack()
    tk.Label(val_vel, text="Pausa entre pasos (ms):").pack(side="left")
    val_velocidad = tk.Scale(val_vel, from_=100, to=2000, orient="horizontal", length=200)
    val_velocidad.set(800)
    val_velocidad.pack(side="left")
    val_widgets["velocidad"] = val_velocidad

    # Leyenda
    val_leyenda = tk.Frame(val_ventana)
    val_leyenda.pack(pady=4)
    for val_texto, val_color in [("Normal", FIJO_COLOR_NORMAL), ("Comparando", FIJO_COLOR_COMPARA),
                         ("Intercambio", FIJO_COLOR_INTERCAMBIO), ("Ordenado", FIJO_COLOR_ORDENADO)]:
        tk.Label(val_leyenda, width=2, bg=val_color).pack(side="left", padx=(10, 2))
        tk.Label(val_leyenda, text=val_texto).pack(side="left")

    # Canvas con columnas verticales
    val_canvas = tk.Canvas(val_ventana, width=700, height=360, bg="white",
                       highlightthickness=1, highlightbackground="gray")
    val_canvas.pack(padx=10, pady=5)
    val_widgets["canvas"] = val_canvas

    val_widgets["estado"] = tk.Label(val_ventana, text="Pulsa 'Iniciar / Reiniciar'",
                                 font=("Arial", 11, "bold"))
    val_widgets["estado"].pack()

    # Registro de la prueba de escritorio
    val_marco_log = tk.Frame(val_ventana)
    val_marco_log.pack(padx=10, pady=8, fill="both", expand=True)
    val_scroll = tk.Scrollbar(val_marco_log)
    val_scroll.pack(side="right", fill="y")
    val_log = tk.Text(val_marco_log, height=12, font=("Courier New", 10),
                  yscrollcommand=val_scroll.set, state="disabled")
    val_log.pack(side="left", fill="both", expand=True)
    val_scroll.config(command=val_log.yview)
    val_widgets["log"] = val_log

    return val_ventana


def main():
    val_ventana = crear_interfaz()
    iniciar()
    val_ventana.mainloop()


if __name__ == "__main__":
    main()
