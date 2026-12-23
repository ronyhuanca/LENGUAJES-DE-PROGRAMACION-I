
import tkinter as tk
from tkinter import ttk, messagebox

FIJO_FONDO = "#FFF5FA"
FIJO_ROSA = "#E6A4C4"
FIJO_ROSA_OSCURO = "#C8759E"
FIJO_LILA = "#C9B5E8"
FIJO_MORADO = "#80618F"
FIJO_TEXTO = "#59445F"
FIJO_BLANCO = "#FFFFFF"
FIJO_VERDE = "#A6CDBB"

val_platos_originales = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45},
    {"nombre": "Chairo", "precio": 5, "unidades": 60},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30}
]

for val_p in val_platos_originales:
    val_p["ingreso"] = val_p["precio"] * val_p["unidades"]


def clave(val_p):
    return (val_p["ingreso"], val_p["unidades"])


def burbuja(val_datos):
    val_lista = [val_p.copy() for val_p in val_datos]
    val_comparaciones = 0
    val_intercambios = 0
    val_pasadas = 0
    val_historial = []

    val_n = len(val_lista)

    for val_i in range(val_n - 1):
        val_bandera = False
        val_pasadas += 1

        for val_j in range(val_n - 1 - val_i):
            val_comparaciones += 1

            if clave(val_lista[val_j]) < clave(val_lista[val_j + 1]):
                val_lista[val_j], val_lista[val_j + 1] = val_lista[val_j + 1], val_lista[val_j]
                val_intercambios += 1
                val_bandera = True

        val_historial.append([val_p["nombre"] for val_p in val_lista])

        if not val_bandera:
            break

    return val_lista, val_comparaciones, val_intercambios, val_pasadas, val_historial


val_ranking, _, _, _, _ = burbuja(val_platos_originales)

val_mejor_caso = [val_p.copy() for val_p in val_ranking]
val_peor_caso = [val_p.copy() for val_p in reversed(val_ranking)]

val_escenarios = {
    "Original": val_platos_originales,
    "Mejor caso": val_mejor_caso,
    "Peor caso": val_peor_caso
}

val_raiz = tk.Tk()
val_raiz.title("Menu Studio | Comedor Universitario")
val_raiz.geometry("1250x850")
val_raiz.minsize(1050, 750)
val_raiz.configure(bg=FIJO_FONDO)

val_estilo = ttk.Style()
val_estilo.theme_use("clam")

val_estilo.configure(
    "Treeview",
    background=FIJO_BLANCO,
    foreground=FIJO_TEXTO,
    rowheight=32,
    fieldbackground=FIJO_BLANCO,
    font=("Segoe UI", 10)
)

val_estilo.configure(
    "Treeview.Heading",
    background=FIJO_ROSA,
    foreground=FIJO_TEXTO,
    font=("Segoe UI", 10, "bold")
)

val_estilo.map(
    "Treeview",
    background=[("selected", FIJO_LILA)],
    foreground=[("selected", FIJO_TEXTO)]
)

val_escenario_actual = "Original"
val_datos_actuales = []
val_resultado_actual = None

val_encabezado = tk.Frame(val_raiz, bg=FIJO_FONDO)
val_encabezado.pack(fill="x", padx=25, pady=(18, 10))

tk.Label(
    val_encabezado,
    text="MENU STUDIO",
    font=("Segoe UI", 24, "bold"),
    bg=FIJO_FONDO,
    fg=FIJO_MORADO
).pack(anchor="w")

tk.Label(
    val_encabezado,
    text="Sistema de analisis de ingresos del comedor universitario",
    font=("Segoe UI", 11),
    bg=FIJO_FONDO,
    fg=FIJO_TEXTO
).pack(anchor="w")

val_barra = tk.Frame(val_raiz, bg=FIJO_FONDO)
val_barra.pack(fill="x", padx=25, pady=8)

tk.Label(
    val_barra,
    text="Seleccionar escenario:",
    bg=FIJO_FONDO,
    fg=FIJO_TEXTO,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=(0, 12))


def boton_estilo(val_texto, val_comando, val_color=FIJO_ROSA):
    return tk.Button(
        val_barra,
        text=val_texto,
        command=val_comando,
        bg=val_color,
        fg=FIJO_TEXTO,
        activebackground=FIJO_LILA,
        activeforeground=FIJO_TEXTO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=8,
        cursor="hand2"
    )


val_contenido = tk.Frame(val_raiz, bg=FIJO_FONDO)
val_contenido.pack(fill="both", expand=True, padx=25, pady=10)

val_tarjetas = tk.Frame(val_contenido, bg=FIJO_FONDO)
val_tarjetas.pack(fill="x", pady=8)

val_valores_tarjetas = {}

def crear_tarjeta(val_titulo, val_clave_tarjeta):
    val_tarjeta = tk.Frame(
        val_tarjetas,
        bg=FIJO_BLANCO,
        highlightbackground=FIJO_ROSA,
        highlightthickness=1
    )
    val_tarjeta.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        val_tarjeta,
        text=val_titulo,
        bg=FIJO_BLANCO,
        fg=FIJO_MORADO,
        font=("Segoe UI", 10, "bold")
    ).pack(pady=(12, 4))

    val_valor = tk.Label(
        val_tarjeta,
        text="0",
        bg=FIJO_BLANCO,
        fg=FIJO_ROSA_OSCURO,
        font=("Segoe UI", 19, "bold")
    )
    val_valor.pack(pady=(0, 12))

    val_valores_tarjetas[val_clave_tarjeta] = val_valor


crear_tarjeta("INGRESO TOTAL", "total")
crear_tarjeta("PROMEDIO", "promedio")
crear_tarjeta("UNIDADES VENDIDAS", "unidades")
crear_tarjeta("PLATOS SOBRE PROMEDIO", "superiores")

val_graficos = tk.Frame(val_contenido, bg=FIJO_FONDO)
val_graficos.pack(fill="x", pady=12)

def crear_grafico(val_titulo):
    val_marco = tk.Frame(
        val_graficos,
        bg=FIJO_BLANCO,
        highlightbackground=FIJO_ROSA,
        highlightthickness=1
    )
    val_marco.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        val_marco,
        text=val_titulo,
        bg=FIJO_BLANCO,
        fg=FIJO_MORADO,
        font=("Segoe UI", 11, "bold")
    ).pack(pady=8)

    val_canvas = tk.Canvas(
        val_marco,
        bg=FIJO_BLANCO,
        height=245,
        highlightthickness=0
    )
    val_canvas.pack(fill="both", expand=True, padx=8, pady=5)

    return val_canvas


val_grafico_ingresos = crear_grafico("INGRESOS POR PLATO (S/)")
val_grafico_unidades = crear_grafico("UNIDADES VENDIDAS")

def dibujar_barras(val_canvas, val_datos, val_campo, val_color, val_prefijo=""):
    val_canvas.delete("all")

    val_ancho = val_canvas.winfo_width()
    if val_ancho < 100:
        val_ancho = 520

    val_alto = 245
    val_maximo = max((val_p[val_campo] for val_p in val_datos), default=1)
    val_maximo = max(val_maximo, 1)

    for val_i, val_p in enumerate(val_datos):
        val_y = 12 + val_i * 29

        val_nombre = val_p["nombre"]
        val_valor = val_p[val_campo]

        val_canvas.create_text(
            5, val_y + 8,
            text=val_nombre,
            anchor="w",
            fill=FIJO_TEXTO,
            font=("Segoe UI", 8)
        )

        val_inicio = 145
        val_fin = val_ancho - 55
        val_longitud = (val_valor / val_maximo) * (val_fin - val_inicio)

        val_canvas.create_rectangle(
            val_inicio, val_y,
            val_fin, val_y + 17,
            fill="#F5EAF1",
            outline=""
        )

        val_canvas.create_rectangle(
            val_inicio, val_y,
            val_inicio + val_longitud, val_y + 17,
            fill=val_color,
            outline=""
        )

        val_canvas.create_text(
            val_ancho - 43, val_y + 8,
            text=f"{val_prefijo}{val_valor}",
            anchor="w",
            fill=FIJO_MORADO,
            font=("Segoe UI", 8, "bold")
        )


val_zona_inferior = tk.Frame(val_contenido, bg=FIJO_FONDO)
val_zona_inferior.pack(fill="both", expand=True, pady=8)

val_marco_tabla = tk.Frame(
    val_zona_inferior,
    bg=FIJO_BLANCO,
    highlightbackground=FIJO_ROSA,
    highlightthickness=1
)
val_marco_tabla.pack(side="left", fill="both", expand=True, padx=(5, 8))

tk.Label(
    val_marco_tabla,
    text="RANKING DE PLATOS",
    bg=FIJO_BLANCO,
    fg=FIJO_MORADO,
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

val_columnas = ("puesto", "plato", "precio", "unidades", "ingreso")

val_tabla = ttk.Treeview(
    val_marco_tabla,
    columns=val_columnas,
    show="headings",
    height=8
)

val_tabla.heading("puesto", text="Puesto")
val_tabla.heading("plato", text="Plato")
val_tabla.heading("precio", text="Precio")
val_tabla.heading("unidades", text="Unidades")
val_tabla.heading("ingreso", text="Ingreso")

val_tabla.column("puesto", width=55, anchor="center")
val_tabla.column("plato", width=155)
val_tabla.column("precio", width=75, anchor="center")
val_tabla.column("unidades", width=85, anchor="center")
val_tabla.column("ingreso", width=90, anchor="center")

val_tabla.pack(fill="both", expand=True, padx=10, pady=5)

val_marco_lateral = tk.Frame(
    val_zona_inferior,
    bg=FIJO_BLANCO,
    highlightbackground=FIJO_ROSA,
    highlightthickness=1,
    width=350
)
val_marco_lateral.pack(side="right", fill="both", padx=5)
val_marco_lateral.pack_propagate(False)

tk.Label(
    val_marco_lateral,
    text="ANALISIS DEL ALGORITMO",
    bg=FIJO_BLANCO,
    fg=FIJO_MORADO,
    font=("Segoe UI", 11, "bold")
).pack(pady=(12, 8))

val_contadores = tk.Label(
    val_marco_lateral,
    text="",
    bg=FIJO_BLANCO,
    fg=FIJO_TEXTO,
    justify="left",
    font=("Segoe UI", 10),
    padx=15
)
val_contadores.pack(anchor="w", pady=5)

tk.Label(
    val_marco_lateral,
    text="BUSQUEDA SECUENCIAL",
    bg=FIJO_BLANCO,
    fg=FIJO_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 5))

val_entrada = tk.Entry(
    val_marco_lateral,
    font=("Segoe UI", 10),
    bg=FIJO_FONDO,
    fg=FIJO_TEXTO,
    relief="flat"
)
val_entrada.pack(fill="x", padx=15, ipady=7)

val_resultado_busqueda = tk.Label(
    val_marco_lateral,
    text="Escribe el nombre de un plato.",
    bg=FIJO_BLANCO,
    fg=FIJO_TEXTO,
    wraplength=300,
    justify="left",
    font=("Segoe UI", 9)
)
val_resultado_busqueda.pack(fill="x", padx=15, pady=8)


def buscar_plato():
    val_nombre = val_entrada.get().strip().lower()

    if not val_nombre:
        messagebox.showwarning("Busqueda", "Escribe un nombre.")
        return

    for val_i, val_p in enumerate(val_platos_originales):
        if val_p["nombre"].lower() == val_nombre:
            val_resultado_busqueda.config(
                text=f"Plato encontrado: {val_p['nombre']}\n"
                     f"Puesto original: {val_i + 1}\n"
                     f"Ingreso: S/ {val_p['ingreso']}",
                fg=FIJO_MORADO
            )
            return

    val_resultado_busqueda.config(
        text="El plato no existe en la lista.",
        fg=FIJO_ROSA_OSCURO
    )


tk.Button(
    val_marco_lateral,
    text="BUSCAR PLATO",
    command=buscar_plato,
    bg=FIJO_ROSA,
    fg=FIJO_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)


def buscar_menor():
    val_ordenados = burbuja(val_platos_originales)[0]

    for val_i, val_p in enumerate(val_ordenados):
        if val_p["ingreso"] < 250:
            val_resultado_busqueda.config(
                text=f"Primer plato con ingreso menor a S/ 250:\n"
                     f"{val_p['nombre']}\n"
                     f"Ingreso: S/ {val_p['ingreso']}\n"
                     f"Puesto: {val_i + 1}",
                fg=FIJO_MORADO
            )
            return


tk.Button(
    val_marco_lateral,
    text="BUSCAR INGRESO MENOR A S/ 250",
    command=buscar_menor,
    bg=FIJO_LILA,
    fg=FIJO_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)

tk.Label(
    val_marco_lateral,
    text="INTERPRETACION",
    bg=FIJO_BLANCO,
    fg=FIJO_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 4))

val_interpretacion = tk.Label(
    val_marco_lateral,
    text="",
    bg=FIJO_BLANCO,
    fg=FIJO_TEXTO,
    font=("Segoe UI", 9),
    justify="left",
    wraplength=315,
    padx=12
)
val_interpretacion.pack(fill="x", pady=5)


def actualizar(val_nombre):
    global val_escenario_actual, val_datos_actuales, val_resultado_actual

    val_escenario_actual = val_nombre

    if val_nombre == "Original":
        val_datos = [val_p.copy() for val_p in val_platos_originales]
    else:
        val_datos = [val_p.copy() for val_p in val_escenarios[val_nombre]]

    val_ordenados, val_comp, val_inter, val_pasadas, val_historial = burbuja(val_datos)

    val_datos_actuales = val_ordenados
    val_resultado_actual = (val_comp, val_inter, val_pasadas)

    val_total = sum(val_p["ingreso"] for val_p in val_platos_originales)
    val_promedio = val_total / len(val_platos_originales)
    val_unidades = sum(val_p["unidades"] for val_p in val_platos_originales)

    val_superiores = sum(
        1 for val_p in val_platos_originales
        if val_p["ingreso"] > val_promedio
    )

    val_valores_tarjetas["total"].config(text=f"S/ {val_total}")
    val_valores_tarjetas["promedio"].config(text=f"S/ {val_promedio:.2f}")
    val_valores_tarjetas["unidades"].config(text=str(val_unidades))
    val_valores_tarjetas["superiores"].config(text=str(val_superiores))

    for val_item in val_tabla.get_children():
        val_tabla.delete(val_item)

    for val_i, val_p in enumerate(val_ordenados):
        val_tabla.insert(
            "",
            "end",
            values=(
                val_i + 1,
                val_p["nombre"],
                f"S/ {val_p['precio']}",
                val_p["unidades"],
                f"S/ {val_p['ingreso']}"
            )
        )

    dibujar_barras(
        val_grafico_ingresos,
        val_ordenados,
        "ingreso",
        FIJO_ROSA_OSCURO,
        "S/"
    )

    dibujar_barras(
        val_grafico_unidades,
        val_ordenados,
        "unidades",
        FIJO_MORADO
    )

    val_contadores.config(
        text=f"Escenario: {val_nombre}\n\n"
             f"Comparaciones: {val_comp}\n"
             f"Intercambios: {val_inter}\n"
             f"Pasadas: {val_pasadas}\n\n"
             f"Orden: mayor a menor\n"
             f"Criterio: ingreso y unidades"
    )

    if val_nombre == "Original":
        val_texto = (
            "Se necesitan intercambios para ordenar los platos. "
            "El algoritmo organiza los ingresos de mayor a menor."
        )
    elif val_nombre == "Mejor caso":
        val_texto = (
            "Los platos ya están ordenados. La bandera detecta "
            "que no existen cambios y detiene el algoritmo "
            "en la primera pasada."
        )
    else:
        val_texto = (
            "Los platos están invertidos. El algoritmo necesita "
            "el máximo número de comparaciones e intercambios "
            "para recuperar el orden."
        )

    val_interpretacion.config(text=val_texto)

    val_entrada.delete(0, tk.END)
    val_resultado_busqueda.config(
        text="Escribe el nombre de un plato.",
        fg=FIJO_TEXTO
    )


boton_estilo(
    "Original",
    lambda: actualizar("Original")
).pack(side="left", padx=4)

boton_estilo(
    "Mejor caso",
    lambda: actualizar("Mejor caso"),
    FIJO_LILA
).pack(side="left", padx=4)

boton_estilo(
    "Peor caso",
    lambda: actualizar("Peor caso"),
    "#E9B6C9"
).pack(side="left", padx=4)

val_pie = tk.Label(
    val_raiz,
    text="MENU STUDIO  |  Algoritmos de ordenamiento  |  Burbuja con bandera",
    bg=FIJO_FONDO,
    fg=FIJO_MORADO,
    font=("Segoe UI", 9, "italic")
)
val_pie.pack(pady=10)

actualizar("Original")

val_raiz.after(
    200,
    lambda: actualizar(val_escenario_actual)
)

val_raiz.mainloop()
