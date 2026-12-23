"""
Visualizador de algoritmos de ordenamiento (tkinter)
- Seleccion, Burbuja, Insercion, Insercion con incremento (Shell) y Quick Sort
- Barras animadas + prueba de escritorio en tabla
- Panel con el codigo C++ del metodo: la linea que se ejecuta se ilumina
- Tonos morados y azules
"""
import random
import re
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------------------------
# Paleta (morados y azules)
# ----------------------------------------------------------------------
FIJO_BG = "#120e2b"          # fondo general
FIJO_PANEL = "#1d1744"       # paneles
FIJO_PANEL2 = "#2a2060"      # paneles claros
FIJO_TXT = "#e8e0ff"         # texto
FIJO_MUTED = "#a99ee0"       # texto secundario
FIJO_BTN_PURPLE = "#7b2cbf"
FIJO_BTN_PURPLE_H = "#9d4edd"
FIJO_BTN_BLUE = "#3a5ce5"
FIJO_BTN_BLUE_H = "#5b7bff"

FIJO_COLORES = {
    "normal": "#4361ee",   # azul
    "cmp": "#a06cd5",      # morado (se compara)
    "swap": "#d8b4fe",     # lila (se mueve / intercambia)
    "pivot": "#5a189a",    # morado oscuro (pivote / menor actual)
    "key": "#90e0ef",      # celeste (clave / posicion actual)
    "sorted": "#48bfe3",   # azul claro (ya ordenado)
}
FIJO_LEYENDA = [
    ("normal", "Sin procesar"),
    ("cmp", "Comparando"),
    ("swap", "Intercambio / desplazo"),
    ("pivot", "Pivote / menor"),
    ("key", "Clave / posicion"),
    ("sorted", "Ordenado"),
]


# ----------------------------------------------------------------------
# Codigo C++ que se muestra en el panel (la linea resaltada sigue la ejecucion)
# ----------------------------------------------------------------------
FIJO_CODIGO = {
    "Seleccion": """void seleccion(int d[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int menor = i;
        for (int j = i + 1; j < n; j++) {
            if (d[j] < d[menor])
                menor = j;
        }
        if (menor != i)
            swap(d[i], d[menor]);
    }
}""",
    "Burbuja": """void burbuja(int d[], int n) {
    for (int p = 1; p < n; p++) {
        bool hubo = false;
        for (int j = 0; j < n - p; j++) {
            if (d[j] > d[j + 1]) {
                swap(d[j], d[j + 1]);
                hubo = true;
            }
        }
        if (!hubo) break;
    }
}""",
    "Insercion": """void insercion(int d[], int n) {
    for (int i = 1; i < n; i++) {
        int clave = d[i];
        int j = i - 1;
        while (j >= 0 && d[j] > clave) {
            d[j + 1] = d[j];
            j--;
        }
        d[j + 1] = clave;
    }
}""",
    "Insercion con incremento": """void shell(int d[], int n) {
    for (int inc = n / 2; inc > 0; inc /= 2) {
        for (int i = inc; i < n; i++) {
            int clave = d[i];
            int j = i;
            while (j >= inc && d[j - inc] > clave) {
                d[j] = d[j - inc];
                j -= inc;
            }
            d[j] = clave;
        }
    }
}""",
    "Quick Sort": """void quickSort(int d[], int ini, int fin) {
    if (ini < fin) {
        int p = particion(d, ini, fin);
        quickSort(d, ini, p - 1);
        quickSort(d, p + 1, fin);
    }
}

int particion(int d[], int ini, int fin) {
    int pivote = d[fin];
    int i = ini - 1;
    for (int j = ini; j < fin; j++) {
        if (d[j] <= pivote) {
            i++;
            swap(d[i], d[j]);
        }
    }
    swap(d[i + 1], d[fin]);
    return i + 1;
}""",
}
FIJO_CODIGO = {val_k: val_v.split("\n") for val_k, val_v in FIJO_CODIGO.items()}


# ----------------------------------------------------------------------
# Algoritmos como generadores.
# Cada paso hace: yield (copia_del_arreglo, marcas, fila_de_tabla, linea_cpp)
#   marcas: {indice: rol}   fila: (referencia, comparacion, accion) o None
#   linea_cpp: indice (desde 0) de la linea de CODIGO que se esta ejecutando
# ----------------------------------------------------------------------
def mk(val_done, *val_pares):
    val_m = {val_k: "sorted" for val_k in val_done}
    for val_idx, val_rol in val_pares:
        val_m[val_idx] = val_rol
    return val_m


def seleccion(val_a):
    val_n = len(val_a)
    yield list(val_a), {}, None, 0
    val_done = set()
    for val_i in range(val_n - 1):
        val_ref = f"Pasada {val_i + 1}"
        val_m = val_i
        yield list(val_a), mk(val_done, (val_i, "key")), None, 1
        yield list(val_a), mk(val_done, (val_i, "key")), None, 2
        yield list(val_a), mk(val_done, (val_i, "key")), None, 3
        for val_j in range(val_i + 1, val_n):
            val_si = val_a[val_j] < val_a[val_m]
            yield (list(val_a), mk(val_done, (val_i, "key"), (val_m, "pivot"), (val_j, "cmp")),
                   (val_ref, f"{val_a[val_j]} < {val_a[val_m]}", f"Si: menor en pos {val_j}" if val_si else "No"), 4)
            if val_si:
                val_m = val_j
                yield list(val_a), mk(val_done, (val_i, "key"), (val_m, "pivot")), None, 5
        if val_m != val_i:
            yield list(val_a), mk(val_done, (val_i, "key"), (val_m, "pivot")), None, 7
            val_a[val_i], val_a[val_m] = val_a[val_m], val_a[val_i]
            yield (list(val_a), mk(val_done, (val_i, "swap"), (val_m, "swap")),
                   (val_ref, "-", f"Intercambio [{val_i}] <-> [{val_m}]"), 8)
        else:
            yield list(val_a), mk(val_done, (val_i, "key")), (val_ref, "-", "Sin intercambio"), 7
        val_done.add(val_i)


def burbuja(val_a):
    val_n = len(val_a)
    yield list(val_a), {}, None, 0
    val_done = set()
    for val_p in range(1, val_n):
        val_ref = f"Pasada {val_p}"
        val_hubo = False
        yield list(val_a), mk(val_done), None, 1
        yield list(val_a), mk(val_done), None, 2
        yield list(val_a), mk(val_done), None, 3
        for val_j in range(val_n - val_p):
            val_c = f"{val_a[val_j]} > {val_a[val_j + 1]}"
            if val_a[val_j] > val_a[val_j + 1]:
                yield list(val_a), mk(val_done, (val_j, "cmp"), (val_j + 1, "cmp")), None, 4
                val_a[val_j], val_a[val_j + 1] = val_a[val_j + 1], val_a[val_j]
                yield (list(val_a), mk(val_done, (val_j, "swap"), (val_j + 1, "swap")),
                       (val_ref, val_c, f"Si: intercambio [{val_j}] <-> [{val_j + 1}]"), 5)
                val_hubo = True
                yield list(val_a), mk(val_done, (val_j, "swap"), (val_j + 1, "swap")), None, 6
            else:
                yield (list(val_a), mk(val_done, (val_j, "cmp"), (val_j + 1, "cmp")),
                       (val_ref, val_c, "No cambia"), 4)
        val_done.add(val_n - val_p)
        yield list(val_a), mk(val_done), None, 9
        if not val_hubo:
            break


def insercion(val_a):
    val_n = len(val_a)
    yield list(val_a), {}, None, 0
    val_done = {0}
    for val_i in range(1, val_n):
        val_ref = f"Pasada {val_i}"
        val_clave = val_a[val_i]
        val_j = val_i - 1
        yield list(val_a), mk(val_done, (val_i, "key")), None, 1
        yield (list(val_a), mk(val_done, (val_i, "key")),
               (val_ref, f"clave = {val_clave}", "Tomo la clave"), 2)
        yield list(val_a), mk(val_done, (val_i, "key")), None, 3
        val_cortado = False
        while val_j >= 0:
            val_c = f"{val_a[val_j]} > {val_clave}"
            if val_a[val_j] > val_clave:
                yield list(val_a), mk(val_done, (val_j, "cmp"), (val_j + 1, "key")), None, 4
                val_a[val_j + 1] = val_a[val_j]
                yield (list(val_a), mk(val_done, (val_j + 1, "swap"), (val_j, "cmp")),
                       (val_ref, val_c, f"Si: desplazo a pos {val_j + 1}"), 5)
                yield list(val_a), mk(val_done, (val_j + 1, "swap"), (val_j, "cmp")), None, 6
                val_j -= 1
            else:
                yield (list(val_a), mk(val_done, (val_j, "cmp"), (val_j + 1, "key")),
                       (val_ref, val_c, "No: se detiene"), 4)
                val_cortado = True
                break
        if not val_cortado:
            yield list(val_a), mk(val_done, (val_j + 1, "key")), None, 4
        val_a[val_j + 1] = val_clave
        yield (list(val_a), mk(val_done, (val_j + 1, "key")),
               (val_ref, "-", f"Inserta {val_clave} en pos {val_j + 1}"), 8)
        val_done = set(range(val_i + 1))


def shell(val_a):
    val_n = len(val_a)
    yield list(val_a), {}, None, 0
    val_inc = val_n // 2
    val_ronda = 0
    while val_inc > 0:
        val_ronda += 1
        val_ref = f"Ronda {val_ronda} (inc={val_inc})"
        yield list(val_a), mk(set()), None, 1
        for val_i in range(val_inc, val_n):
            val_clave = val_a[val_i]
            val_j = val_i
            yield list(val_a), mk(set(), (val_i, "key")), None, 2
            yield (list(val_a), mk(set(), (val_i, "key")),
                   (val_ref, f"clave = {val_clave}", f"Tomo la clave de pos {val_i}"), 3)
            yield list(val_a), mk(set(), (val_i, "key")), None, 4
            val_cortado = False
            while val_j >= val_inc:
                val_c = f"{val_a[val_j - val_inc]} > {val_clave}"
                if val_a[val_j - val_inc] > val_clave:
                    yield list(val_a), mk(set(), (val_j - val_inc, "cmp"), (val_j, "key")), None, 5
                    val_a[val_j] = val_a[val_j - val_inc]
                    yield (list(val_a), mk(set(), (val_j, "swap"), (val_j - val_inc, "cmp")),
                           (val_ref, val_c, f"Si: desplazo a pos {val_j}"), 6)
                    yield list(val_a), mk(set(), (val_j, "swap"), (val_j - val_inc, "cmp")), None, 7
                    val_j -= val_inc
                else:
                    yield (list(val_a), mk(set(), (val_j - val_inc, "cmp"), (val_j, "key")),
                           (val_ref, val_c, "No: se detiene"), 5)
                    val_cortado = True
                    break
            if not val_cortado:
                yield list(val_a), mk(set(), (val_j, "key")), None, 5
            val_a[val_j] = val_clave
            yield (list(val_a), mk(set(), (val_j, "key")),
                   (val_ref, "-", f"Inserta {val_clave} en pos {val_j}"), 9)
        val_inc //= 2


def _particion(val_a, val_lo, val_hi, val_done, val_st):
    val_st["n"] += 1
    val_ref = f"Particion {val_st['n']} [{val_lo}..{val_hi}]"
    val_pivote = val_a[val_hi]
    val_i = val_lo - 1
    yield list(val_a), mk(val_done, (val_hi, "pivot")), None, 8
    yield (list(val_a), mk(val_done, (val_hi, "pivot")),
           (val_ref, f"pivote = {val_pivote}", f"i = {val_i}"), 9)
    yield list(val_a), mk(val_done, (val_hi, "pivot")), None, 10
    yield list(val_a), mk(val_done, (val_hi, "pivot")), None, 11
    for val_j in range(val_lo, val_hi):
        val_c = f"{val_a[val_j]} <= {val_pivote}"
        if val_a[val_j] <= val_pivote:
            yield list(val_a), mk(val_done, (val_hi, "pivot"), (val_j, "cmp")), None, 12
            val_i += 1
            yield list(val_a), mk(val_done, (val_hi, "pivot"), (val_i, "key"), (val_j, "cmp")), None, 13
            val_a[val_i], val_a[val_j] = val_a[val_j], val_a[val_i]
            yield (list(val_a), mk(val_done, (val_hi, "pivot"), (val_i, "swap"), (val_j, "swap")),
                   (val_ref, val_c, f"Si: i={val_i}, intercambio [{val_i}] <-> [{val_j}]"), 14)
        else:
            yield (list(val_a), mk(val_done, (val_hi, "pivot"), (val_j, "cmp")), (val_ref, val_c, "No"), 12)
    val_p = val_i + 1
    val_a[val_p], val_a[val_hi] = val_a[val_hi], val_a[val_p]
    val_done.add(val_p)
    yield (list(val_a), mk(val_done, (val_p, "pivot")),
           (val_ref, f"P = i+1 = {val_i}+1 = {val_p}", f"Intercambio [{val_p}] <-> [{val_hi}]"), 17)
    yield list(val_a), mk(val_done, (val_p, "pivot")), None, 18
    return val_p


def _qs(val_a, val_lo, val_hi, val_done, val_st):
    if val_lo < val_hi:
        yield list(val_a), mk(val_done), None, 1
        yield list(val_a), mk(val_done), None, 2
        val_p = yield from _particion(val_a, val_lo, val_hi, val_done, val_st)
        yield list(val_a), mk(val_done), None, 3
        yield from _qs(val_a, val_lo, val_p - 1, val_done, val_st)
        yield list(val_a), mk(val_done), None, 4
        yield from _qs(val_a, val_p + 1, val_hi, val_done, val_st)
    elif val_lo == val_hi:
        val_done.add(val_lo)


def quick(val_a):
    yield list(val_a), mk(set()), None, 0
    yield from _qs(val_a, 0, len(val_a) - 1, set(), {"n": 0})


FIJO_ALGORITMOS = {
    "Seleccion": seleccion,
    "Burbuja": burbuja,
    "Insercion": insercion,
    "Insercion con incremento": shell,
    "Quick Sort": quick,
}


# ----------------------------------------------------------------------
# Interfaz grafica
# ----------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Visualizador de ordenamientos")
        self.geometry("1420x800")
        self.minsize(1100, 680)
        self.configure(bg=FIJO_BG)

        self.original = [64, 25, 12, 22, 11]
        self.estado = (list(self.original), {})
        self.gen = None
        self.algo = None
        self.corriendo = False
        self.after_id = None
        self.pasos = 0
        self.botones_algo = {}

        self._estilos()
        self._construir()
        self.mostrar_codigo(None)
        self.dibujar(*self.estado)

    # ---------- construccion ----------
    def _estilos(self):
        val_st = ttk.Style(self)
        val_st.theme_use("clam")
        val_st.configure("Treeview", background=FIJO_PANEL, fieldbackground=FIJO_PANEL,
                     foreground=FIJO_TXT, rowheight=24, borderwidth=0,
                     font=("Consolas", 10))
        val_st.configure("Treeview.Heading", background=FIJO_BTN_PURPLE, foreground="white",
                     font=("Segoe UI", 10, "bold"), relief="flat")
        val_st.map("Treeview", background=[("selected", FIJO_BTN_BLUE)])
        val_st.map("Treeview.Heading", background=[("active", FIJO_BTN_PURPLE_H)])
        val_st.configure("Vertical.TScrollbar", background=FIJO_PANEL2, troughcolor=FIJO_PANEL,
                     bordercolor=FIJO_PANEL, arrowcolor=FIJO_TXT)

    def _boton(self, val_padre, val_texto, val_comando, val_color, val_hover, val_ancho=None):
        val_b = tk.Button(val_padre, text=val_texto, command=val_comando, bg=val_color, fg="white",
                      activebackground=val_hover, activeforeground="white",
                      relief="flat", bd=0, cursor="hand2", padx=12, pady=7,
                      font=("Segoe UI", 10, "bold"), width=val_ancho)
        val_b.bind("<Enter>", lambda val_e: val_b.config(bg=val_hover) if val_b["state"] != "disabled" else None)
        val_b.bind("<Leave>", lambda val_e: val_b.config(bg=val_b._color))
        val_b._color = val_color
        val_b._hover = val_hover
        return val_b

    def _construir(self):
        # Titulo
        tk.Label(self, text="Visualizador de algoritmos de ordenamiento",
                 bg=FIJO_BG, fg=FIJO_TXT, font=("Segoe UI", 18, "bold")).pack(pady=(12, 2))
        tk.Label(self, text="Elige un metodo y mira como se ordenan las barras y que linea de C++ se ejecuta",
                 bg=FIJO_BG, fg=FIJO_MUTED, font=("Segoe UI", 10)).pack()

        # Entrada de valores
        val_f1 = tk.Frame(self, bg=FIJO_PANEL)
        val_f1.pack(fill="x", padx=14, pady=(10, 4))
        tk.Label(val_f1, text="Valores (separados por coma o espacio):", bg=FIJO_PANEL,
                 fg=FIJO_TXT, font=("Segoe UI", 10)).pack(side="left", padx=(10, 6), pady=10)
        self.entrada = tk.Entry(val_f1, width=34, bg=FIJO_PANEL2, fg="white",
                                insertbackground="white", relief="flat",
                                font=("Consolas", 11))
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.entrada.pack(side="left", padx=4, ipady=4)
        self.entrada.bind("<Return>", lambda val_e: self.cargar())
        self._boton(val_f1, "Cargar valores", self.cargar, FIJO_BTN_BLUE, FIJO_BTN_BLUE_H).pack(side="left", padx=6)
        self._boton(val_f1, "Aleatorio", self.aleatorio, FIJO_BTN_PURPLE, FIJO_BTN_PURPLE_H).pack(side="left", padx=2)

        # Botones de algoritmos
        val_f2 = tk.Frame(self, bg=FIJO_BG)
        val_f2.pack(fill="x", padx=14, pady=4)
        for val_k, val_nombre in enumerate(FIJO_ALGORITMOS):
            val_color, val_hover = (FIJO_BTN_PURPLE, FIJO_BTN_PURPLE_H) if val_k % 2 == 0 else (FIJO_BTN_BLUE, FIJO_BTN_BLUE_H)
            val_b = self._boton(val_f2, val_nombre, lambda val_n=val_nombre: self.iniciar(val_n), val_color, val_hover)
            val_b.pack(side="left", expand=True, fill="x", padx=3)
            self.botones_algo[val_nombre] = val_b

        # Controles
        val_f3 = tk.Frame(self, bg=FIJO_BG)
        val_f3.pack(fill="x", padx=14, pady=4)
        self.b_pausa = self._boton(val_f3, "Pausar", self.pausar, FIJO_PANEL2, FIJO_BTN_PURPLE)
        self.b_pausa.pack(side="left", padx=3)
        self.b_paso = self._boton(val_f3, "Paso a paso", self.un_paso, FIJO_PANEL2, FIJO_BTN_BLUE)
        self.b_paso.pack(side="left", padx=3)
        self._boton(val_f3, "Reiniciar", self.reiniciar, FIJO_PANEL2, FIJO_BTN_PURPLE).pack(side="left", padx=3)
        tk.Label(val_f3, text="Velocidad:", bg=FIJO_BG, fg=FIJO_TXT,
                 font=("Segoe UI", 10)).pack(side="left", padx=(24, 4))
        self.vel = tk.Scale(val_f3, from_=1, to=100, orient="horizontal", length=200,
                            bg=FIJO_BG, fg=FIJO_TXT, troughcolor=FIJO_PANEL2, highlightthickness=0,
                            activebackground=FIJO_BTN_PURPLE_H, bd=0)
        self.vel.set(60)
        self.vel.pack(side="left")
        self.lbl_estado = tk.Label(val_f3, text="Listo", bg=FIJO_BG, fg=FIJO_MUTED,
                                   font=("Segoe UI", 10, "italic"))
        self.lbl_estado.pack(side="right", padx=8)

        # Cuerpo: izquierda (barras + tabla) y derecha (codigo C++)
        val_cuerpo = tk.Frame(self, bg=FIJO_BG)
        val_cuerpo.pack(fill="both", expand=True, padx=14, pady=(2, 12))

        val_der = tk.Frame(val_cuerpo, bg=FIJO_PANEL)
        val_der.pack(side="right", fill="y", padx=(10, 0))
        val_izq = tk.Frame(val_cuerpo, bg=FIJO_BG)
        val_izq.pack(side="left", fill="both", expand=True)

        # --- izquierda: canvas, leyenda, tabla
        self.canvas = tk.Canvas(val_izq, bg=FIJO_PANEL, height=300, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, pady=(4, 2))
        self.canvas.bind("<Configure>", lambda val_e: self.dibujar(*self.estado))

        val_f4 = tk.Frame(val_izq, bg=FIJO_BG)
        val_f4.pack(fill="x")
        for val_clave, val_texto in FIJO_LEYENDA:
            tk.Label(val_f4, bg=FIJO_COLORES[val_clave], width=2).pack(side="left", padx=(8, 3), pady=4)
            tk.Label(val_f4, text=val_texto, bg=FIJO_BG, fg=FIJO_MUTED,
                     font=("Segoe UI", 9)).pack(side="left")

        val_f5 = tk.Frame(val_izq, bg=FIJO_BG)
        val_f5.pack(fill="both", expand=True, pady=(4, 0))
        tk.Label(val_f5, text="Prueba de escritorio", bg=FIJO_BG, fg=FIJO_TXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        val_cols = ("paso", "ref", "comp", "accion", "arreglo")
        self.tabla = ttk.Treeview(val_f5, columns=val_cols, show="headings", height=7)
        for val_c, val_t, val_w in zip(val_cols, ("Paso", "Referencia", "Comparacion", "Accion", "Arreglo"),
                           (45, 170, 120, 220, 300)):
            self.tabla.heading(val_c, text=val_t)
            self.tabla.column(val_c, width=val_w, anchor="w")
        self.tabla.tag_configure("par", background=FIJO_PANEL)
        self.tabla.tag_configure("impar", background="#241c52")
        self.tabla.tag_configure("mov", foreground="#d8b4fe")
        val_sb = ttk.Scrollbar(val_f5, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=val_sb.set)
        val_sb.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- derecha: codigo C++
        val_cab = tk.Frame(val_der, bg=FIJO_PANEL)
        val_cab.pack(fill="x", padx=8, pady=(8, 4))
        self.lbl_codigo = tk.Label(val_cab, text="Codigo C++", bg=FIJO_PANEL, fg=FIJO_TXT,
                                   font=("Segoe UI", 11, "bold"))
        self.lbl_codigo.pack(side="left")
        self._boton(val_cab, "Copiar", self.copiar_codigo, FIJO_BTN_BLUE, FIJO_BTN_BLUE_H).pack(side="right")

        val_marco = tk.Frame(val_der, bg=FIJO_PANEL)
        val_marco.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.codigo = tk.Text(val_marco, width=54, bg="#17123a", fg=FIJO_TXT, relief="flat",
                              font=("Consolas", 11), wrap="none", cursor="arrow",
                              padx=6, pady=6, spacing1=2, spacing3=2,
                              selectbackground=FIJO_BTN_BLUE, highlightthickness=0)
        val_sy = ttk.Scrollbar(val_marco, orient="vertical", command=self.codigo.yview)
        val_sx = ttk.Scrollbar(val_marco, orient="horizontal", command=self.codigo.xview)
        self.codigo.configure(yscrollcommand=val_sy.set, xscrollcommand=val_sx.set)
        val_sy.pack(side="right", fill="y")
        val_sx.pack(side="bottom", fill="x")
        self.codigo.pack(side="left", fill="both", expand=True)
        # etiquetas de color (la ultima creada tiene mayor prioridad)
        self.codigo.tag_configure("num", foreground="#6f64b5")
        self.codigo.tag_configure("kw", foreground="#9d8cff")
        self.codigo.tag_configure("tipo", foreground="#4cc9f0")
        self.codigo.tag_configure("lit", foreground="#d8b4fe")
        self.codigo.tag_configure("actual", background="#6d4aff", foreground="#ffffff")

    # ---------- panel de codigo ----------
    def mostrar_codigo(self, val_nombre):
        val_t = self.codigo
        val_t.config(state="normal")
        val_t.delete("1.0", "end")
        if val_nombre is None:
            self.lbl_codigo.config(text="Codigo C++")
            val_t.insert("1.0", "\n  Elige un metodo para ver\n  su codigo en C++ aqui.\n\n"
                            "  La linea que se esta\n  ejecutando se ilumina.")
            val_t.tag_add("lit", "1.0", "end")
            val_t.config(state="disabled")
            return
        self.lbl_codigo.config(text=f"Codigo C++ - {val_nombre}")
        val_lineas = FIJO_CODIGO[val_nombre]
        for val_k, val_linea in enumerate(val_lineas, start=1):
            val_t.insert("end", f"{val_k:>2}  {val_linea}\n")
        # colores de sintaxis
        for val_k, val_linea in enumerate(val_lineas, start=1):
            val_t.tag_add("num", f"{val_k}.0", f"{val_k}.2")
            for val_patron, val_tag in ((r"\b(for|while|if|else|return|break)\b", "kw"),
                                (r"\b(void|int|bool)\b", "tipo"),
                                (r"\b(true|false)\b|\b\d+\b", "lit")):
                for val_m in re.finditer(val_patron, val_linea):
                    val_t.tag_add(val_tag, f"{val_k}.{val_m.start() + 4}", f"{val_k}.{val_m.end() + 4}")
        val_t.config(state="disabled")

    def resaltar(self, val_linea):
        val_t = self.codigo
        val_t.tag_remove("actual", "1.0", "end")
        if val_linea is None:
            return
        val_n = val_linea + 1
        val_t.tag_add("actual", f"{val_n}.0", f"{val_n}.end+1c")
        val_t.see(f"{val_n}.0")

    def copiar_codigo(self):
        if self.algo is None:
            messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
            return
        self.clipboard_clear()
        self.clipboard_append("\n".join(FIJO_CODIGO[self.algo]))
        self.lbl_estado.config(text="Codigo C++ copiado al portapapeles")

    # ---------- datos ----------
    def _leer_valores(self):
        val_txt = self.entrada.get().replace(",", " ").split()
        try:
            val_vals = [int(val_x) for val_x in val_txt]
        except ValueError:
            messagebox.showerror("Valores no validos", "Escribe solo numeros enteros.")
            return None
        if not 2 <= len(val_vals) <= 30:
            messagebox.showerror("Cantidad no valida", "Ingresa entre 2 y 30 valores.")
            return None
        return val_vals

    def cargar(self):
        val_vals = self._leer_valores()
        if val_vals is None:
            return
        self.original = val_vals
        self.reiniciar()

    def aleatorio(self):
        val_n = random.randint(8, 15)
        self.original = random.sample(range(5, 100), val_n)
        self.entrada.delete(0, "end")
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.reiniciar()

    # ---------- dibujo ----------
    def dibujar(self, val_arr, val_marcas):
        self.estado = (val_arr, val_marcas)
        val_c = self.canvas
        val_c.delete("all")
        val_w, val_h = val_c.winfo_width(), val_c.winfo_height()
        if val_w < 50 or val_h < 50 or not val_arr:
            return
        val_n = len(val_arr)
        val_margen, val_arriba, val_abajo = 24, 26, 26
        val_bw = (val_w - 2 * val_margen) / val_n
        val_lo, val_hi = min(val_arr), max(val_arr)
        val_rango = val_hi - val_lo + 1
        val_base = val_h - val_abajo
        val_alto = val_h - val_arriba - val_abajo
        val_tam = max(7, min(13, int(val_bw / 3.2)))
        for val_i, val_v in enumerate(val_arr):
            val_x0 = val_margen + val_i * val_bw + val_bw * 0.08
            val_x1 = val_margen + (val_i + 1) * val_bw - val_bw * 0.08
            val_y0 = val_base - val_alto * (val_v - val_lo + 1) / val_rango
            val_rol = val_marcas.get(val_i, "normal")
            val_borde = "#ffffff" if val_rol in ("swap", "pivot", "key") else FIJO_COLORES[val_rol]
            val_c.create_rectangle(val_x0, val_y0, val_x1, val_base, fill=FIJO_COLORES[val_rol], outline=val_borde,
                               width=2 if val_borde == "#ffffff" else 1)
            val_c.create_text((val_x0 + val_x1) / 2, val_y0 - 9, text=str(val_v), fill=FIJO_TXT,
                          font=("Segoe UI", val_tam, "bold"))
            val_c.create_text((val_x0 + val_x1) / 2, val_base + 12, text=str(val_i), fill=FIJO_MUTED,
                          font=("Segoe UI", max(7, val_tam - 2)))

    # ---------- ejecucion ----------
    def _cancelar(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.corriendo = False

    def _marcar_boton(self, val_nombre):
        for val_n, val_b in self.botones_algo.items():
            val_b.config(relief="sunken" if val_n == val_nombre else "flat")

    def _preparar(self, val_nombre):
        self._cancelar()
        self.algo = val_nombre
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        val_trabajo = list(self.original)
        self.gen = FIJO_ALGORITMOS[val_nombre](val_trabajo)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(val_nombre)
        self._marcar_boton(val_nombre)
        self.lbl_estado.config(text=f"{val_nombre}: inicial {self.original}")

    def iniciar(self, val_nombre):
        self._preparar(val_nombre)
        self.corriendo = True
        self.b_pausa.config(text="Pausar")
        self._tick()

    def _tick(self):
        if not self.corriendo:
            return
        if self._paso():
            val_delay = 1060 - self.vel.get() * 10
            self.after_id = self.after(val_delay, self._tick)

    def _paso(self):
        if self.gen is None:
            return False
        try:
            val_arr, val_marcas, val_fila, val_linea = next(self.gen)
        except StopIteration:
            self._terminar()
            return False
        self.dibujar(val_arr, val_marcas)
        self.resaltar(val_linea)
        if val_fila:
            self.pasos += 1
            val_ref, val_comp, val_acc = val_fila
            val_n = len(self.tabla.get_children())
            tags = ["par" if val_n % 2 == 0 else "impar"]
            if any(val_p in val_acc for val_p in ("ntercambio", "splazo", "nserta")):
                tags.append("mov")
            self.tabla.insert("", "end", values=(self.pasos, val_ref, val_comp, val_acc,
                                                 "[" + ", ".join(map(str, val_arr)) + "]"),
                              tags=tags)
            self.tabla.yview_moveto(1)
            self.lbl_estado.config(text=f"{self.algo}: paso {self.pasos}")
        return True

    def _terminar(self):
        self._cancelar()
        self.gen = None
        val_arr = self.estado[0]
        self.dibujar(val_arr, {val_i: "sorted" for val_i in range(len(val_arr))})
        self.resaltar(None)
        self.lbl_estado.config(text=f"{self.algo}: ordenado en {self.pasos} pasos")
        self.b_pausa.config(text="Pausar")

    def pausar(self):
        if self.gen is None:
            return
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        else:
            self.corriendo = True
            self.b_pausa.config(text="Pausar")
            self._tick()

    def un_paso(self):
        if self.gen is None:
            if self.algo is None:
                messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
                return
            self._preparar(self.algo)
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        self._paso()

    def reiniciar(self):
        self._cancelar()
        self.gen = None
        self.algo = None
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        self._marcar_boton(None)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(None)
        self.lbl_estado.config(text="Listo")
        self.b_pausa.config(text="Pausar")


if __name__ == "__main__":
    App().mainloop()
