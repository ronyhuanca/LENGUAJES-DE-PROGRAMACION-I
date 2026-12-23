
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

FIJO_FONDO = "#FFF5FA"
FIJO_BLANCO = "#FFFFFF"
FIJO_ROSA = "#D98CB5"
FIJO_ROSA_OSCURO = "#B96794"
FIJO_LILA = "#C7A9D8"
FIJO_LILA_CLARO = "#F0E5F3"
FIJO_TEXTO = "#754A68"
FIJO_GRIS = "#A58C9D"
FIJO_VERDE = "#A8C9B5"

val_raiz = tk.Tk()
val_raiz.title("Sort Studio | Laboratorio de Ordenamiento")
val_raiz.geometry("1150x780")
val_raiz.minsize(950, 680)
val_raiz.configure(bg=FIJO_FONDO)

val_datos = []
val_pasos = None
val_ejecutando = False
val_velocidad = 600
val_after_id = None

val_ultimo_arreglo = []
val_ultimos_activos = ()

# =====================================================
# FUNCIONES GENERALES
# =====================================================

def formato(val_a):
    return "[" + ", ".join(map(str, val_a)) + "]"


def evento(val_mensaje, val_a, val_activos=()):
    yield val_mensaje, val_a.copy(), val_activos


def escribir(val_mensaje):
    val_consola.config(state="normal")
    val_consola.insert("end", val_mensaje + "\n")
    val_consola.see("end")
    val_consola.config(state="disabled")


def limpiar_consola():
    val_consola.config(state="normal")
    val_consola.delete("1.0", "end")
    val_consola.config(state="disabled")


def cancelar_evento():
    global val_after_id

    if val_after_id is not None:
        val_raiz.after_cancel(val_after_id)
        val_after_id = None


# =====================================================
# 1. METODO DE SELECCION
# =====================================================

def seleccion(val_a):
    val_n = len(val_a)

    for val_i in range(val_n - 1):
        val_m = val_i

        yield from evento(
            f"\nPASADA {val_i+1}: i = {val_i}. "
            f"Menor inicial = {val_a[val_m]}",
            val_a, (val_m,)
        )

        for val_j in range(val_i + 1, val_n):

            val_mensaje = (
                f"j = {val_j}: datos[{val_j}] = {val_a[val_j]} "
                f"< datos[{val_m}] = {val_a[val_m]}?"
            )

            if val_a[val_j] < val_a[val_m]:
                val_m = val_j
                val_mensaje += f" SI. Nuevo menor = {val_a[val_m]}, posicion {val_m}"
            else:
                val_mensaje += " NO."

            yield from evento(val_mensaje, val_a, (val_j, val_m))

        if val_m != val_i:
            val_a[val_i], val_a[val_m] = val_a[val_m], val_a[val_i]

            yield from evento(
                f"Intercambio: datos[{val_i}] <-> datos[{val_m}]",
                val_a, (val_i, val_m)
            )
        else:
            yield from evento(
                "El menor ya esta en su posicion. No hay intercambio.",
                val_a, (val_i,)
            )

        yield from evento(
            "Resultado de la pasada: " + formato(val_a), val_a
        )


# =====================================================
# 2. METODO BURBUJA
# =====================================================

def burbuja(val_a):
    val_n = len(val_a)

    for val_i in range(val_n - 1):
        val_cambio = False

        yield from evento(
            f"\nPASADA {val_i+1}: j varia de 0 a {val_n-2-val_i}",
            val_a
        )

        for val_j in range(val_n - 1 - val_i):

            val_mensaje = (
                f"j = {val_j}: datos[{val_j}] = {val_a[val_j]} "
                f"> datos[{val_j+1}] = {val_a[val_j+1]}?"
            )

            if val_a[val_j] > val_a[val_j+1]:
                val_a[val_j], val_a[val_j+1] = val_a[val_j+1], val_a[val_j]
                val_cambio = True

                val_mensaje += (
                    " SI. Intercambio -> " + formato(val_a)
                )
            else:
                val_mensaje += " NO. No se intercambia."

            yield from evento(val_mensaje, val_a, (val_j, val_j+1))

        yield from evento(
            "Resultado de la pasada: " + formato(val_a), val_a
        )

        if not val_cambio:
            yield from evento(
                "No hubo intercambios. El arreglo ya esta ordenado.",
                val_a
            )
            break


# =====================================================
# 3. METODO DE INSERCION
# =====================================================

def insercion(val_a):
    val_n = len(val_a)

    for val_i in range(1, val_n):
        val_temp = val_a[val_i]
        val_j = val_i

        yield from evento(
            f"\nPASADA {val_i}: temp = {val_temp}, posicion = {val_i}",
            val_a, (val_i,)
        )

        while val_j > 0:

            val_mensaje = (
                f"datos[{val_j-1}] = {val_a[val_j-1]} > temp = {val_temp}?"
            )

            if val_a[val_j-1] > val_temp:
                val_mensaje += f" SI. Desplaza {val_a[val_j-1]} a la derecha."

                val_a[val_j] = val_a[val_j-1]

                yield from evento(
                    val_mensaje, val_a, (val_j-1, val_j)
                )

                val_j -= 1

                yield from evento(
                    "Estado actual: " + formato(val_a), val_a
                )

            else:
                val_mensaje += " NO. Se detiene el desplazamiento."

                yield from evento(
                    val_mensaje, val_a, (val_j-1,)
                )
                break

        val_a[val_j] = val_temp

        yield from evento(
            f"Se inserta {val_temp} en la posicion {val_j}",
            val_a, (val_j,)
        )

        yield from evento(
            "Resultado: " + formato(val_a), val_a
        )


# =====================================================
# 4. METODO SHELL SORT
# =====================================================

def shell(val_a):
    val_n = len(val_a)
    val_gap = val_n // 2
    val_pasada = 1

    while val_gap > 0:

        yield from evento(
            f"\nPASADA {val_pasada}: INCREMENTO (GAP) = {val_gap}",
            val_a
        )

        for val_i in range(val_gap, val_n):

            val_temp = val_a[val_i]
            val_j = val_i

            yield from evento(
                f"\ni = {val_i}, temp = {val_temp}",
                val_a, (val_i,)
            )

            while val_j >= val_gap:

                val_indice = val_j - val_gap

                val_mensaje = (
                    f"datos[{val_indice}] = {val_a[val_indice]} "
                    f"> temp = {val_temp}?"
                )

                if val_a[val_indice] > val_temp:

                    val_mensaje += (
                        f" SI. Desplaza {val_a[val_indice]} "
                        f"a la posicion {val_j}."
                    )

                    val_a[val_j] = val_a[val_indice]

                    yield from evento(
                        val_mensaje, val_a, (val_indice, val_j)
                    )

                    val_j -= val_gap

                    yield from evento(
                        "Estado actual: " + formato(val_a), val_a
                    )

                else:
                    val_mensaje += " NO."
                    yield from evento(
                        val_mensaje, val_a, (val_indice,)
                    )
                    break

            val_a[val_j] = val_temp

            yield from evento(
                f"Se inserta {val_temp} en la posicion {val_j}",
                val_a, (val_j,)
            )

        yield from evento(
            f"Resultado de la pasada {val_pasada}: {formato(val_a)}",
            val_a
        )

        val_gap //= 2
        val_pasada += 1


# =====================================================
# 5. METODO QUICK SORT
# =====================================================

def particion(val_a, val_inicio, val_fin):

    val_pivote = val_a[val_fin]
    val_i = val_inicio - 1

    yield from evento(
        f"\nPARTICION [{val_inicio}...{val_fin}]",
        val_a
    )

    yield from evento(
        f"Pivote = datos[{val_fin}] = {val_pivote}",
        val_a, (val_fin,)
    )

    for val_j in range(val_inicio, val_fin):

        val_mensaje = (
            f"j = {val_j}: datos[{val_j}] = {val_a[val_j]} "
            f"<= pivote ({val_pivote})?"
        )

        if val_a[val_j] <= val_pivote:

            val_i += 1

            if val_i != val_j:
                val_a[val_i], val_a[val_j] = val_a[val_j], val_a[val_i]
                val_mensaje += (
                    f" SI. i = {val_i}. Intercambio."
                )
            else:
                val_mensaje += (
                    f" SI. i = {val_i}. Sin intercambio."
                )

        else:
            val_mensaje += " NO."

        yield from evento(
            val_mensaje, val_a, (val_j, val_i, val_fin)
        )

    val_p = val_i + 1

    yield from evento(
        f"P = i + 1 = {val_i} + 1 = {val_p}",
        val_a, (val_p,)
    )

    val_a[val_p], val_a[val_fin] = val_a[val_fin], val_a[val_p]

    yield from evento(
        f"Intercambio final: datos[{val_p}] <-> datos[{val_fin}]",
        val_a, (val_p, val_fin)
    )

    yield from evento(
        "Resultado de la particion: " + formato(val_a),
        val_a, (val_p,)
    )

    return val_p


def quickSort(val_a, val_inicio, val_fin):

    if val_inicio < val_fin:

        val_p = yield from particion(val_a, val_inicio, val_fin)

        yield from evento(
            f"\nSubarreglo izquierdo: [{val_inicio}...{val_p-1}]",
            val_a
        )

        yield from quickSort(val_a, val_inicio, val_p - 1)

        yield from evento(
            f"\nSubarreglo derecho: [{val_p+1}...{val_fin}]",
            val_a
        )

        yield from quickSort(val_a, val_p + 1, val_fin)


# =====================================================
# VISUALIZACION DE BARRAS
# =====================================================

def dibujar_barras(val_a, val_activos=()):

    val_lienzo.delete("all")

    if not val_a:
        return

    val_ancho = val_lienzo.winfo_width()
    val_alto = val_lienzo.winfo_height()

    if val_ancho < 100:
        val_ancho = 600

    if val_alto < 100:
        val_alto = 250

    val_maximo = max(abs(val_x) for val_x in val_a) or 1

    val_espacio = val_ancho / len(val_a)
    val_centro = val_alto * 0.68

    val_margen = 30
    val_altura_maxima = val_alto * 0.53

    # Linea de referencia

    val_lienzo.create_line(
        0, val_centro, val_ancho, val_centro,
        fill="#E9D8E8",
        width=2
    )

    for val_i, val_valor in enumerate(val_a):

        val_x1 = val_i * val_espacio + 5
        val_x2 = (val_i + 1) * val_espacio - 5

        val_altura = (
            abs(val_valor) / val_maximo * val_altura_maxima
        )

        if val_valor >= 0:
            val_y1 = val_centro - val_altura
            val_y2 = val_centro
        else:
            val_y1 = val_centro
            val_y2 = val_centro + val_altura

        val_color = FIJO_ROSA if val_i in val_activos else FIJO_LILA

        val_lienzo.create_rectangle(
            val_x1, val_y1, val_x2, val_y2,
            fill=val_color,
            outline=""
        )

        # Valor de la barra

        val_lienzo.create_text(
            (val_x1+val_x2)/2,
            val_y1 - 12 if val_valor >= 0 else val_y2 + 12,
            text=str(val_valor),
            fill=FIJO_TEXTO,
            font=("Arial", 10, "bold")
        )

        # Indice

        val_lienzo.create_text(
            (val_x1+val_x2)/2,
            val_alto - 15,
            text=str(val_i),
            fill=FIJO_GRIS,
            font=("Arial", 9)
        )

    val_lienzo.create_text(
        10, 10,
        text="INDICES",
        anchor="nw",
        fill=FIJO_GRIS,
        font=("Arial", 8, "bold")
    )


# =====================================================
# CONTROL DE LA ANIMACION
# =====================================================

def siguiente():

    global val_ejecutando, val_after_id
    global val_ultimo_arreglo, val_ultimos_activos

    val_after_id = None

    if not val_ejecutando:
        return

    try:

        val_mensaje, val_arreglo, val_activos = next(val_pasos)

        escribir(val_mensaje)

        val_ultimo_arreglo = val_arreglo.copy()
        val_ultimos_activos = val_activos

        dibujar_barras(val_arreglo, val_activos)

        val_after_id = val_raiz.after(
            val_velocidad,
            siguiente
        )

    except StopIteration:

        val_ejecutando = False

        val_ultimo_arreglo = val_datos.copy()
        val_ultimos_activos = ()

        escribir("\n" + "=" * 45)
        escribir("ORDENAMIENTO COMPLETADO")
        escribir("=" * 45)

        escribir(
            "Resultado final: " + formato(val_datos)
        )

        dibujar_barras(val_datos)

        val_estado.config(
            text="ORDENAMIENTO FINALIZADO",
            fg=FIJO_VERDE
        )


# =====================================================
# INICIAR ORDENAMIENTO
# =====================================================

def iniciar():

    global val_datos, val_pasos, val_ejecutando
    global val_ultimo_arreglo, val_ultimos_activos

    if val_ejecutando:
        return

    cancelar_evento()

    try:

        val_texto = val_entrada.get().strip()

        if not val_texto:
            raise ValueError

        val_valores = [
            val_x.strip()
            for val_x in val_texto.split(",")
        ]

        if any(not val_x for val_x in val_valores):
            raise ValueError

        val_datos = [int(val_x) for val_x in val_valores]

        if len(val_datos) > 100:
            messagebox.showerror(
                "Limite excedido",
                "El maximo permitido es de 100 numeros."
            )
            return

    except ValueError:

        messagebox.showerror(
            "Error de entrada",
            "Ingresa numeros enteros separados por comas."
        )
        return

    limpiar_consola()

    val_ultimo_arreglo = val_datos.copy()
    val_ultimos_activos = ()

    escribir("=" * 45)
    escribir("          PRUEBA DE ESCRITORIO")
    escribir("=" * 45)

    escribir("\nDATOS GENERALES:")

    escribir(
        "Cantidad de elementos: " + str(len(val_datos))
    )

    escribir(
        "Indices: " + ", ".join(
            f"datos[{val_i}] = {val_x}"
            for val_i, val_x in enumerate(val_datos)
        )
    )

    escribir(
        "\nArreglo inicial: " + formato(val_datos)
    )

    val_metodo = val_opcion.get()

    if val_metodo == "Seleccion":
        val_pasos = seleccion(val_datos)

    elif val_metodo == "Burbuja":
        val_pasos = burbuja(val_datos)

    elif val_metodo == "Insercion":
        val_pasos = insercion(val_datos)

    elif val_metodo == "Shell":
        val_pasos = shell(val_datos)

    elif val_metodo == "Quick Sort":
        val_pasos = quickSort(
            val_datos, 0, len(val_datos) - 1
        )

    val_ejecutando = True

    val_estado.config(
        text="ORDENAMIENTO EN EJECUCION",
        fg=FIJO_ROSA_OSCURO
    )

    siguiente()


# =====================================================
# DETENER ORDENAMIENTO
# =====================================================

def detener():

    global val_ejecutando

    if val_ejecutando:

        val_ejecutando = False
        cancelar_evento()

        escribir("\nPROCESO DETENIDO.")

        val_estado.config(
            text="PROCESO DETENIDO",
            fg=FIJO_ROSA_OSCURO
        )


# =====================================================
# REINICIAR
# =====================================================

def reiniciar():

    global val_ejecutando, val_pasos
    global val_datos, val_ultimo_arreglo, val_ultimos_activos

    val_ejecutando = False

    cancelar_evento()

    val_pasos = None
    val_datos = []

    val_ultimo_arreglo = []
    val_ultimos_activos = ()

    limpiar_consola()

    dibujar_barras([])

    escribir(
        "Ingresa los datos y selecciona un metodo."
    )

    val_estado.config(
        text="ESPERANDO DATOS",
        fg=FIJO_GRIS
    )


# =====================================================
# VELOCIDAD
# =====================================================

def cambiar_velocidad(val_valor):

    global val_velocidad

    val_velocidad = int(float(val_valor))


# =====================================================
# INTERFAZ GRAFICA
# =====================================================

# ESTILOS

val_estilo = ttk.Style()

val_estilo.theme_use("clam")

val_estilo.configure(
    "TRadiobutton",
    background=FIJO_BLANCO,
    foreground=FIJO_TEXTO,
    font=("Arial", 10),
    padding=5
)

val_estilo.map(
    "TRadiobutton",
    foreground=[("selected", FIJO_ROSA_OSCURO)],
    background=[("active", FIJO_LILA_CLARO)]
)

# ENCABEZADO

val_encabezado = tk.Frame(
    val_raiz,
    bg=FIJO_FONDO
)

val_encabezado.pack(
    fill="x",
    pady=(18, 12)
)

tk.Label(
    val_encabezado,
    text="SORT STUDIO",
    bg=FIJO_FONDO,
    fg=FIJO_ROSA_OSCURO,
    font=("Georgia", 27, "bold")
).pack()

tk.Label(
    val_encabezado,
    text="Laboratorio de algoritmos de ordenamiento",
    bg=FIJO_FONDO,
    fg=FIJO_TEXTO,
    font=("Arial", 10)
).pack(pady=3)


# PANEL PRINCIPAL

val_principal = tk.Frame(
    val_raiz,
    bg=FIJO_FONDO
)

val_principal.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# =====================================================
# MENU LATERAL
# =====================================================

val_izquierda = tk.Frame(
    val_principal,
    bg=FIJO_BLANCO,
    padx=18,
    pady=16,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

val_izquierda.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

tk.Label(
    val_izquierda,
    text="METODOS",
    bg=FIJO_BLANCO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 12))


val_opcion = tk.StringVar(value="Seleccion")

for val_nombre in [
    "Seleccion",
    "Burbuja",
    "Insercion",
    "Shell",
    "Quick Sort"
]:

    ttk.Radiobutton(
        val_izquierda,
        text=val_nombre,
        variable=val_opcion,
        value=val_nombre
    ).pack(anchor="w", pady=4)


# ENTRADA DE DATOS

tk.Label(
    val_izquierda,
    text="INGRESA TUS DATOS",
    bg=FIJO_BLANCO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 10, "bold")
).pack(
    anchor="w",
    pady=(25, 7)
)

val_entrada = tk.Entry(
    val_izquierda,
    width=24,
    font=("Arial", 11),
    bg=FIJO_FONDO,
    fg=FIJO_TEXTO,
    relief="flat",
    insertbackground=FIJO_ROSA_OSCURO
)

val_entrada.pack(
    pady=5,
    ipady=8
)

val_entrada.insert(
    0,
    "64, 25, 12, 22, 11"
)

tk.Label(
    val_izquierda,
    text="Separados por comas",
    bg=FIJO_BLANCO,
    fg=FIJO_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# BOTONES

def crear_boton(val_texto, val_color, val_comando, fg=FIJO_BLANCO):

    return tk.Button(
        val_izquierda,
        text=val_texto,
        bg=val_color,
        fg=fg,
        activebackground=val_color,
        activeforeground=FIJO_BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Arial", 9, "bold"),
        command=val_comando,
        pady=10
    )


crear_boton(
    "INICIAR ORDENAMIENTO",
    FIJO_ROSA,
    iniciar
).pack(
    fill="x",
    pady=(22, 7)
)

crear_boton(
    "DETENER",
    FIJO_LILA,
    detener
).pack(
    fill="x",
    pady=5
)

crear_boton(
    "REINICIAR",
    "#E9D8E8",
    reiniciar,
    FIJO_TEXTO
).pack(
    fill="x",
    pady=5
)


# CONTROL DE VELOCIDAD

tk.Label(
    val_izquierda,
    text="VELOCIDAD DE ANIMACION",
    bg=FIJO_BLANCO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 8)
)

val_escala = ttk.Scale(
    val_izquierda,
    from_=100,
    to=1500,
    orient="horizontal",
    command=cambiar_velocidad
)

val_escala.set(600)

val_escala.pack(
    fill="x",
    pady=5
)

tk.Label(
    val_izquierda,
    text="Rapida                    Lenta",
    bg=FIJO_BLANCO,
    fg=FIJO_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# ESTADO

tk.Label(
    val_izquierda,
    text="ESTADO DEL PROCESO",
    bg=FIJO_BLANCO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 7)
)

val_estado = tk.Label(
    val_izquierda,
    text="ESPERANDO DATOS",
    bg=FIJO_BLANCO,
    fg=FIJO_GRIS,
    font=("Arial", 8, "bold")
)

val_estado.pack(anchor="w")


# PANEL DERECHO

val_derecha = tk.Frame(
    val_principal,
    bg=FIJO_FONDO
)

val_derecha.pack(
    side="right",
    fill="both",
    expand=True
)


# VISUALIZACION

tk.Label(
    val_derecha,
    text="VISUALIZACION EN BARRAS",
    bg=FIJO_FONDO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(0, 8)
)


val_marco_grafico = tk.Frame(
    val_derecha,
    bg=FIJO_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

val_marco_grafico.pack(
    fill="x"
)

val_lienzo = tk.Canvas(
    val_marco_grafico,
    bg=FIJO_BLANCO,
    height=270,
    highlightthickness=0
)

val_lienzo.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# PRUEBA DE ESCRITORIO

tk.Label(
    val_derecha,
    text="PRUEBA DE ESCRITORIO",
    bg=FIJO_FONDO,
    fg=FIJO_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(15, 8)
)


val_marco_consola = tk.Frame(
    val_derecha,
    bg=FIJO_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

val_marco_consola.pack(
    fill="both",
    expand=True
)

val_consola = tk.Text(
    val_marco_consola,
    bg=FIJO_BLANCO,
    fg=FIJO_TEXTO,
    font=("Consolas", 10),
    relief="flat",
    wrap="word",
    padx=12,
    pady=12,
    spacing1=3,
    spacing3=3,
    state="disabled"
)

val_barra_scroll = ttk.Scrollbar(
    val_marco_consola,
    orient="vertical",
    command=val_consola.yview
)

val_consola.configure(
    yscrollcommand=val_barra_scroll.set
)

val_barra_scroll.pack(
    side="right",
    fill="y"
)

val_consola.pack(
    side="left",
    fill="both",
    expand=True
)


# REDIBUJAR AL CAMBIAR EL TAMANO DE VENTANA

def redibujar(val_event):

    if val_ultimo_arreglo:
        dibujar_barras(
            val_ultimo_arreglo,
            val_ultimos_activos
        )


val_lienzo.bind(
    "<Configure>",
    redibujar
)


# MENSAJE INICIAL

escribir(
    "Ingresa los datos y selecciona un metodo."
)

val_raiz.after(
    200,
    lambda: dibujar_barras([])
)

# INICIAR APLICACION

val_raiz.mainloop()

