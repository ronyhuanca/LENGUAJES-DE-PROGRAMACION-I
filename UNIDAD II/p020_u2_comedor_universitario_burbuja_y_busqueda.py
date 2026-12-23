import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import random
import statistics
import difflib
from datetime import datetime

# Datos iniciales de ejemplo (puedes agregar, editar o borrar platos en vivo)
FIJO_PLATOS_INICIALES = [
    ["Ceviche Clásico", 28.0, 12],   # Ingreso: 336.0
    ["Lomo Saltado", 26.0, 10],      # Ingreso: 260.0
    ["Ají de Gallina", 20.0, 12],    # Ingreso: 240.0
    ["Arroz con Pollo", 15.0, 15],   # Ingreso: 225.0
    ["Causa Rellena", 12.0, 14],     # Ingreso: 168.0
    ["Anticuchos", 22.0, 8],         # Ingreso: 176.0
]

FIJO_POOL_PLATOS = [
    "Ceviche Clásico", "Lomo Saltado", "Ají de Gallina", "Arroz con Pollo",
    "Causa Rellena", "Anticuchos", "Rocoto Relleno", "Pachamanca", "Trucha Frita",
    "Chairo Puneño", "Cuy Chactado", "Tallarín Saltado", "Papa a la Huancaína",
    "Sopa Wantán", "Pollo a la Brasa", "Tacu Tacu", "Cau Cau", "Parihuela",
]

FIJO_UMBRAL_DEFECTO = 250.0


# ==============================================================================
# ALGORITMOS: BURBUJA CON BANDERA (2 CRITERIOS) Y BÚSQUEDA SECUENCIAL
# ==============================================================================
def burbuja_bandera_dos_criterios(val_platos, val_frames=None):
    """
    Ordena de MAYOR a MENOR usando dos criterios:
      Criterio 1: Ingreso total (índice 3), descendente.
      Criterio 2: Unidades vendidas (índice 2), descendente (desempate).
    Si 'frames' es una lista, guarda cada comparación para animarla/explicarla:
      (copia_del_arreglo, j, hubo_intercambio, numero_de_pasada)
    Retorna: (lista_ordenada, comparaciones, intercambios, pasadas)
    """
    val_arr = [val_fila[:] for val_fila in val_platos]
    n = len(val_arr)
    val_comparaciones = 0
    val_intercambios = 0
    val_pasadas = 0

    if val_frames is not None:
        val_frames.append(([val_f[:] for val_f in val_arr], None, False, 0))

    for val_i in range(n - 1):
        val_bandera_cambio = False
        val_pasadas += 1
        for val_j in range(n - 1 - val_i):
            val_comparaciones += 1
            val_actual = (val_arr[val_j][3], val_arr[val_j][2])
            val_siguiente = (val_arr[val_j + 1][3], val_arr[val_j + 1][2])
            val_cambio = val_actual < val_siguiente

            if val_cambio:
                val_arr[val_j], val_arr[val_j + 1] = val_arr[val_j + 1], val_arr[val_j]
                val_intercambios += 1
                val_bandera_cambio = True

            if val_frames is not None:
                val_frames.append(([val_f[:] for val_f in val_arr], val_j, val_cambio, val_pasadas))

        if not val_bandera_cambio:
            break

    return val_arr, val_comparaciones, val_intercambios, val_pasadas


def busqueda_secuencial_nombre(val_ranking, val_nombre_buscado):
    """Retorna: (puesto_1_based_o_None, plato_o_None, pasos_recorridos)"""
    val_objetivo = val_nombre_buscado.strip().lower()
    val_pasos = 0
    for val_idx, val_plato in enumerate(val_ranking):
        val_pasos += 1
        if val_plato[0].strip().lower() == val_objetivo:
            return val_idx + 1, val_plato, val_pasos
    return None, None, val_pasos


def busqueda_secuencial_primer_menor_umbral(val_ranking, val_umbral=250.0):
    """Primer plato del ranking con ingreso < umbral. Retorna (puesto, plato, pasos)"""
    val_pasos = 0
    for val_idx, val_plato in enumerate(val_ranking):
        val_pasos += 1
        if val_plato[3] < val_umbral:
            return val_idx + 1, val_plato, val_pasos
    return None, None, val_pasos


def busqueda_secuencial_todos_menor_umbral(val_ranking, val_umbral=250.0):
    """Todos los platos con ingreso < umbral. Retorna (lista_de_(puesto, plato), pasos)"""
    val_encontrados = []
    val_pasos = 0
    for val_idx, val_plato in enumerate(val_ranking):
        val_pasos += 1
        if val_plato[3] < val_umbral:
            val_encontrados.append((val_idx + 1, val_plato))
    return val_encontrados, val_pasos


# ==============================================================================
# TOOLTIP SENCILLO
# ==============================================================================
class Tooltip:
    def __init__(self, val_widget, val_texto):
        self.widget = val_widget
        self.texto = val_texto
        self.tip = None
        val_widget.bind("<Enter>", self.mostrar, add="+")
        val_widget.bind("<Leave>", self.ocultar, add="+")

    def mostrar(self, _=None):
        if self.tip:
            return
        val_x = self.widget.winfo_rootx() + 10
        val_y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{val_x}+{val_y}")
        tk.Label(self.tip, text=self.texto, bg="#FDE68A", fg="#1E1B4B",
                 font=("Segoe UI", 8), padx=6, pady=2, relief="solid", bd=1).pack()

    def ocultar(self, _=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None


# ==============================================================================
# INTERFAZ GRÁFICA DINÁMICA (TONOS AZULES Y MORADOS)
# ==============================================================================
class AppRankingPlatosDinamico:
    def __init__(self, val_root):
        self.root = val_root
        self.root.title("Ranking de Platos Dinámico PRO - Burbuja con Bandera & Búsqueda")
        self.root.geometry("1300x840")
        self.root.minsize(1100, 740)

        # Paleta Azul y Morado
        self.c_bg = "#0E0B24"
        self.c_panel = "#1A153E"
        self.c_card = "#251E54"
        self.c_header = "#3B0764"
        self.c_btn_morado = "#7C3AED"
        self.c_btn_azul = "#2563EB"
        self.c_btn_rosa = "#DB2777"
        self.c_btn_gris = "#4338CA"
        self.c_lavanda = "#C4B5FD"
        self.c_celeste = "#7DD3FC"
        self.c_texto = "#F8FAFC"

        self.platos_base = [val_fila[:] for val_fila in FIJO_PLATOS_INICIALES]
        self.historial = []            # pila para deshacer
        self.resaltados = set()        # puestos resaltados
        self.umbral_actual = FIJO_UMBRAL_DEFECTO
        self.frames = []
        self.original = []
        self.anim_data = None
        self.anim_hl = None
        self.anim_job = None
        self.anim_i = 0
        self.animando = False
        self.barras = []
        self.reporte_plano = ""

        self.var_umbral = tk.StringVar(value="250")
        self.var_filtro = tk.StringVar()
        self.var_metrica = tk.StringVar(value="ingreso")
        self.var_vel = tk.IntVar(value=450)

        self.construir_menu()
        self.construir_ui()
        self.configurar_atajos()
        self.recalcular_todo()
        self.actualizar_reloj()
        self.status("Listo ✨ Agrega platos, ordena y busca. (Ayuda → Atajos de teclado)")

    # ------------------------------------------------------------------ utilidades UI
    def boton(self, val_parent, val_texto, val_color, val_comando, val_tip=None, **val_kw):
        val_b = tk.Button(val_parent, text=val_texto, bg=val_color, fg="white", activebackground=self.c_lavanda,
                      activeforeground="#1E1B4B", font=("Segoe UI", 9, "bold"), relief="flat",
                      padx=val_kw.pop("padx", 10), pady=val_kw.pop("pady", 4), cursor="hand2",
                      command=val_comando, **val_kw)
        if val_tip:
            Tooltip(val_b, val_tip)
        return val_b

    def status(self, val_texto):
        self.lbl_status.config(text=val_texto)

    def actualizar_reloj(self):
        self.lbl_reloj.config(text=datetime.now().strftime("📅 %d/%m/%Y  🕒 %H:%M:%S"))
        self.root.after(1000, self.actualizar_reloj)

    def crear_texto(self, val_parent):
        val_marco = tk.Frame(val_parent, bg=self.c_card)
        val_sb = tk.Scrollbar(val_marco)
        val_sb.pack(side="right", fill="y")
        val_txt = tk.Text(val_marco, bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9.5), wrap="word",
                      relief="flat", padx=10, pady=8, yscrollcommand=val_sb.set, state="disabled")
        val_txt.pack(side="left", fill="both", expand=True)
        val_sb.config(command=val_txt.yview)
        val_txt.tag_configure("h", foreground=self.c_lavanda, font=("Segoe UI", 10.5, "bold"))
        val_txt.tag_configure("ok", foreground="#86EFAC")
        val_txt.tag_configure("warn", foreground="#F9A8D4")
        val_txt.tag_configure("info", foreground=self.c_celeste)
        val_txt.tag_configure("dim", foreground="#94A3B8", font=("Segoe UI", 8.5, "italic"))
        val_txt.tag_configure("n", foreground=self.c_texto)
        return val_marco, val_txt

    def escribir(self, val_txt, val_partes):
        val_txt.config(state="normal")
        val_txt.delete("1.0", tk.END)
        for val_contenido, val_tag in val_partes:
            val_txt.insert(tk.END, val_contenido, val_tag)
        val_txt.config(state="disabled")

    # ------------------------------------------------------------------ menú
    def construir_menu(self):
        val_barra = tk.Menu(self.root)
        val_m_arch = tk.Menu(val_barra, tearoff=0)
        val_m_arch.add_command(label="📂 Importar CSV…", command=self.importar_csv)
        val_m_arch.add_command(label="💾 Exportar ranking a CSV…  (Ctrl+S)", command=self.exportar_csv)
        val_m_arch.add_command(label="📝 Exportar reporte a TXT…", command=self.exportar_reporte)
        val_m_arch.add_separator()
        val_m_arch.add_command(label="Salir", command=self.root.destroy)
        val_barra.add_cascade(label="Archivo", menu=val_m_arch)

        val_m_edit = tk.Menu(val_barra, tearoff=0)
        val_m_edit.add_command(label="↶ Deshacer  (Ctrl+Z)", command=self.deshacer)
        val_m_edit.add_command(label="🎲 Datos aleatorios  (Ctrl+R)", command=self.datos_aleatorios)
        val_m_edit.add_command(label="↺ Restaurar ejemplo  (F5)", command=self.restaurar_ejemplo)
        val_barra.add_cascade(label="Edición", menu=val_m_edit)

        val_m_ayuda = tk.Menu(val_barra, tearoff=0)
        val_m_ayuda.add_command(label="⌨️ Atajos de teclado", command=self.mostrar_atajos)
        val_m_ayuda.add_command(label="ℹ️ Acerca del algoritmo", command=self.mostrar_acerca)
        val_barra.add_cascade(label="Ayuda", menu=val_m_ayuda)
        self.root.config(menu=val_barra)

    def mostrar_atajos(self):
        messagebox.showinfo(
            "Atajos de teclado",
            "Enter (en formulario)  →  Guardar / Añadir\n"
            "Enter (en búsqueda)  →  Buscar plato\n"
            "Supr  →  Eliminar plato(s) seleccionado(s)\n"
            "Ctrl+Z  →  Deshacer\n"
            "Ctrl+S  →  Exportar CSV\n"
            "Ctrl+R  →  Datos aleatorios\n"
            "F5  →  Restaurar ejemplo\n"
            "Esc  →  Limpiar resaltado y campos\n"
            "Doble clic en fila  →  Resaltar en el gráfico\n"
            "Clic derecho en fila  →  Menú contextual\n"
            "Clic en una barra  →  Resalta ese plato"
        )

    def mostrar_acerca(self):
        messagebox.showinfo(
            "Burbuja con bandera",
            "Burbuja con bandera compara pares adyacentes y los intercambia si están\n"
            "en el orden incorrecto. Si en una pasada NO hubo intercambios, la bandera\n"
            "queda en falso y el algoritmo se detiene antes.\n\n"
            "Criterios (de mayor a menor):\n  1° Ingreso total (precio × unidades)\n  2° Unidades vendidas (desempate)\n\n"
            "Mejor caso: n-1 comparaciones, 0 intercambios, 1 pasada.\n"
            "Peor caso: n(n-1)/2 comparaciones e intercambios."
        )

    # ------------------------------------------------------------------ construcción
    def construir_ui(self):
        # Encabezado
        val_header = tk.Frame(self.root, bg=self.c_header, pady=10, padx=20)
        val_header.pack(fill="x")
        tk.Label(
            val_header,
            text="🍽️ RANKING DINÁMICO DE PLATOS • BURBUJA CON BANDERA & BÚSQUEDA SECUENCIAL",
            font=("Segoe UI", 14, "bold"), bg=self.c_header, fg="#F3E8FF"
        ).pack(side="left")

        # Barra de herramientas
        val_tools = tk.Frame(self.root, bg=self.c_panel, padx=14, pady=6)
        val_tools.pack(fill="x")
        for val_texto, val_color, val_cmd, val_tip in [
            ("↶ Deshacer", self.c_btn_gris, self.deshacer, "Revierte el último cambio (Ctrl+Z)"),
            ("↺ Restaurar", "#4C1D95", self.restaurar_ejemplo, "Vuelve a los 6 platos de ejemplo (F5)"),
            ("🎲 Aleatorio", self.c_btn_morado, self.datos_aleatorios, "Genera platos y ventas al azar (Ctrl+R)"),
            ("📂 Importar CSV", self.c_btn_azul, self.importar_csv, "Columnas: Plato, Precio, Unidades"),
            ("💾 Exportar CSV", self.c_btn_azul, self.exportar_csv, "Guarda el ranking actual (Ctrl+S)"),
            ("📝 Exportar reporte", self.c_btn_morado, self.exportar_reporte, "Guarda el reporte completo en .txt"),
            ("🧹 Limpiar resaltado", self.c_btn_rosa, self.limpiar_resaltado, "Quita los resaltados (Esc)"),
        ]:
            self.boton(val_tools, val_texto, val_color, val_cmd, val_tip).pack(side="left", padx=(0, 6))

        # Barra de estado (abajo)
        val_barra = tk.Frame(self.root, bg=self.c_header, padx=12, pady=4)
        val_barra.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(val_barra, text="", bg=self.c_header, fg="#F3E8FF", font=("Segoe UI", 9), anchor="w")
        self.lbl_status.pack(side="left", fill="x", expand=True)
        self.lbl_reloj = tk.Label(val_barra, text="", bg=self.c_header, fg=self.c_celeste, font=("Segoe UI", 9, "bold"))
        self.lbl_reloj.pack(side="right")

        # Cuerpo principal
        val_main = tk.Frame(self.root, bg=self.c_bg, padx=14, pady=12)
        val_main.pack(fill="both", expand=True)

        val_left = tk.Frame(val_main, bg=self.c_bg)
        val_left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        val_right = tk.Frame(val_main, bg=self.c_panel, padx=12, pady=12, width=500)
        val_right.pack(side="right", fill="both")
        val_right.pack_propagate(False)

        self.construir_formulario(val_left)
        self.construir_tabla(val_left)
        self.construir_grafico(val_left)
        self.construir_panel_derecho(val_right)

    def construir_formulario(self, val_left):
        val_form_box = tk.LabelFrame(
            val_left, text=" ➕ Gestión Dinámica de Platos (Agregar / Actualizar / Eliminar) ",
            font=("Segoe UI", 10, "bold"), bg=self.c_panel, fg=self.c_celeste,
            bd=1, relief="solid", padx=10, pady=8)
        val_form_box.pack(fill="x", pady=(0, 8))

        def lbl(val_txt, val_c):
            tk.Label(val_form_box, text=val_txt, bg=self.c_panel, fg=self.c_texto,
                     font=("Segoe UI", 9)).grid(row=0, column=val_c, padx=(0, 4))

        def ent(val_w, val_c):
            val_e = tk.Entry(val_form_box, width=val_w, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9))
            val_e.grid(row=0, column=val_c, padx=(0, 10))
            val_e.bind("<Return>", lambda val_ev: self.guardar_plato())
            return val_e

        lbl("Plato:", 0); self.ent_nombre = ent(18, 1)
        lbl("Precio (S/):", 2); self.ent_precio = ent(8, 3)
        lbl("Unidades:", 4); self.ent_unidades = ent(8, 5)

        self.boton(val_form_box, "Guardar / Añadir", self.c_btn_morado, self.guardar_plato,
                   "Si el plato ya existe, lo actualiza", padx=8, pady=3).grid(row=0, column=6, padx=(0, 5))
        self.boton(val_form_box, "Eliminar Sel.", self.c_btn_azul, self.eliminar_seleccionado,
                   "Elimina los platos seleccionados (Supr)", padx=8, pady=3).grid(row=0, column=7, padx=(0, 5))
        self.boton(val_form_box, "✖ Campos", self.c_btn_gris, self.limpiar_campos,
                   "Vacía el formulario", padx=8, pady=3).grid(row=0, column=8)

    def construir_tabla(self, val_left):
        val_fila_titulo = tk.Frame(val_left, bg=self.c_bg)
        val_fila_titulo.pack(fill="x", pady=(2, 4))
        tk.Label(
            val_fila_titulo,
            text="🏆 Ranking (1° Ingreso ↓ | 2° Unidades ↓)",
            font=("Segoe UI", 10.5, "bold"), bg=self.c_bg, fg=self.c_lavanda
        ).pack(side="left")

        val_ent_f = tk.Entry(val_fila_titulo, textvariable=self.var_filtro, width=18, bg=self.c_panel, fg="white",
                         insertbackground="white", font=("Segoe UI", 9))
        val_ent_f.pack(side="right")
        tk.Label(val_fila_titulo, text="🔍 Filtrar:", bg=self.c_bg, fg=self.c_celeste,
                 font=("Segoe UI", 9)).pack(side="right", padx=(0, 4))
        self.var_filtro.trace_add("write", lambda *val_a: self.actualizar_tabla())

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("MoradoAzul.Treeview", background=self.c_panel, foreground=self.c_texto,
                        fieldbackground=self.c_panel, rowheight=26, font=("Segoe UI", 9.5))
        style.configure("MoradoAzul.Treeview.Heading", background="#4C1D95", foreground="#F3E8FF",
                        font=("Segoe UI", 9.5, "bold"))
        style.map("MoradoAzul.Treeview", background=[("selected", "#6D28D9")])
        style.configure("TNotebook", background=self.c_panel, borderwidth=0)
        style.configure("TNotebook.Tab", background="#312E81", foreground="#E0E7FF",
                        padding=(10, 4), font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", self.c_btn_morado)])

        val_cont = tk.Frame(val_left, bg=self.c_bg)
        val_cont.pack(fill="x", pady=(0, 8))
        val_cols = ("Puesto", "Plato", "Precio (S/)", "Unidades", "Ingreso (S/)", "% Total", "vs Promedio")
        self.tree = ttk.Treeview(val_cont, columns=val_cols, show="headings", height=7,
                                 style="MoradoAzul.Treeview", selectmode="extended")
        val_anchos = [80, 150, 85, 75, 95, 70, 105]
        for val_col, val_w in zip(val_cols, val_anchos):
            self.tree.heading(val_col, text=val_col)
            self.tree.column(val_col, anchor="center" if val_col != "Plato" else "w", width=val_w)
        val_sb = ttk.Scrollbar(val_cont, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=val_sb.set)
        self.tree.pack(side="left", fill="x", expand=True)
        val_sb.pack(side="right", fill="y")

        self.tree.tag_configure("destacado", background="#5B21B6", foreground="#FFFBEB")
        self.tree.tag_configure("bajo_umbral", background="#1E3A8A", foreground="#E0F2FE")
        self.tree.tag_configure("podio", foreground="#FDE68A")
        self.tree.bind("<<TreeviewSelect>>", self.on_select_fila)
        self.tree.bind("<Delete>", lambda val_e: self.eliminar_seleccionado())
        self.tree.bind("<Double-1>", self.doble_clic_fila)
        self.tree.bind("<Button-3>", self.menu_contextual)
        self.tree.bind("<Button-2>", self.menu_contextual)

        self.menu_ctx = tk.Menu(self.root, tearoff=0)
        self.menu_ctx.add_command(label="✏️ Cargar en el formulario", command=self.ctx_cargar)
        self.menu_ctx.add_command(label="⭐ Resaltar en el gráfico", command=self.ctx_resaltar)
        self.menu_ctx.add_command(label="📋 Copiar nombre", command=self.ctx_copiar)
        self.menu_ctx.add_separator()
        self.menu_ctx.add_command(label="🗑️ Eliminar", command=self.eliminar_seleccionado)

    def construir_grafico(self, val_left):
        val_fila = tk.Frame(val_left, bg=self.c_bg)
        val_fila.pack(fill="x", pady=(0, 4))
        tk.Label(val_fila, text="📊 Gráfico dinámico", font=("Segoe UI", 10, "bold"),
                 bg=self.c_bg, fg=self.c_celeste).pack(side="left")
        for val_texto, val_valor in [("Ingreso (S/)", "ingreso"), ("Unidades", "unidades")]:
            tk.Radiobutton(val_fila, text=val_texto, value=val_valor, variable=self.var_metrica, bg=self.c_bg,
                           fg=self.c_texto, selectcolor=self.c_card, activebackground=self.c_bg,
                           activeforeground=self.c_lavanda, font=("Segoe UI", 9),
                           command=self.dibujar_grafico).pack(side="left", padx=(10, 0))
        tk.Label(val_fila, text="Línea rosa = promedio | Celeste = umbral | Azul ≥ umbral | Morado < umbral",
                 bg=self.c_bg, fg="#94A3B8", font=("Segoe UI", 8)).pack(side="right")

        self.canvas = tk.Canvas(val_left, bg=self.c_panel, height=250, highlightthickness=1,
                                highlightbackground="#6D28D9")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda val_e: self.dibujar_grafico())
        self.canvas.bind("<Button-1>", self.click_grafico)

    def construir_panel_derecho(self, val_right):
        # ---- búsqueda
        val_search_box = tk.Frame(val_right, bg=self.c_card, padx=10, pady=10)
        val_search_box.pack(fill="x", pady=(0, 8))
        tk.Label(val_search_box, text="🔎 Búsqueda Secuencial en Vivo", font=("Segoe UI", 10, "bold"),
                 bg=self.c_card, fg="#EDE9FE").pack(anchor="w")

        val_row_b = tk.Frame(val_search_box, bg=self.c_card)
        val_row_b.pack(fill="x", pady=(6, 0))
        self.ent_buscar = tk.Entry(val_row_b, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9.5))
        self.ent_buscar.insert(0, "Ceviche Clásico")
        self.ent_buscar.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.ent_buscar.bind("<Return>", lambda val_e: self.buscar_plato_interactivo())
        self.boton(val_row_b, "Buscar plato", self.c_btn_morado, self.buscar_plato_interactivo,
                   "Búsqueda secuencial por nombre (Enter)", padx=8).pack(side="left")

        val_row_u = tk.Frame(val_search_box, bg=self.c_card)
        val_row_u.pack(fill="x", pady=(8, 0))
        tk.Label(val_row_u, text="Umbral S/", bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9)).pack(side="left")
        val_e_u = tk.Entry(val_row_u, textvariable=self.var_umbral, width=7, bg=self.c_bg, fg="white",
                       insertbackground="white", font=("Segoe UI", 9.5), justify="center")
        val_e_u.pack(side="left", padx=(4, 6))
        val_e_u.bind("<Return>", lambda val_e: self.aplicar_umbral())
        self.boton(val_row_u, "Aplicar", self.c_btn_gris, self.aplicar_umbral,
                   "Cambia el umbral en todo el reporte y el gráfico", padx=6, pady=2).pack(side="left", padx=(0, 6))
        self.boton(val_row_u, "1° < umbral", self.c_btn_azul, self.buscar_menor_umbral_interactivo,
                   "Primer plato del ranking bajo el umbral", padx=6, pady=2).pack(side="left", padx=(0, 4))
        self.boton(val_row_u, "Todos < umbral", self.c_btn_rosa, self.buscar_todos_menor_umbral,
                   "Recorre todo el ranking y marca los que no llegan", padx=6, pady=2).pack(side="left")

        self.lbl_busqueda_vivo = tk.Label(val_search_box, text="Listo para buscar en el ranking ordenado.",
                                          font=("Segoe UI", 9), bg=self.c_card, fg=self.c_celeste,
                                          wraplength=450, justify="left")
        self.lbl_busqueda_vivo.pack(anchor="w", pady=(8, 0))

        # ---- pestañas
        self.nb = ttk.Notebook(val_right)
        self.nb.pack(fill="both", expand=True)
        val_f1, self.txt_reporte = self.crear_texto(self.nb)
        val_f2, self.txt_traza = self.crear_texto(self.nb)
        val_f3, self.txt_stats = self.crear_texto(self.nb)
        self.nb.add(val_f1, text="📋 Reporte")
        self.nb.add(val_f2, text="🫧 Paso a paso")
        self.nb.add(val_f3, text="📈 Estadísticas")
        self.tab_traza = val_f2

        # ---- controles de animación y copia
        val_ctrl = tk.Frame(val_right, bg=self.c_panel, pady=8)
        val_ctrl.pack(fill="x")
        self.btn_anim = self.boton(val_ctrl, "▶ Animar burbuja", self.c_btn_morado, self.toggle_animacion,
                                   "Muestra cada comparación sobre el gráfico (con los datos sin ordenar)")
        self.btn_anim.pack(side="left")
        tk.Label(val_ctrl, text="  Velocidad:", bg=self.c_panel, fg=self.c_texto, font=("Segoe UI", 8)).pack(side="left")
        tk.Scale(val_ctrl, from_=900, to=80, orient="horizontal", variable=self.var_vel, showvalue=False,
                 length=90, bg=self.c_panel, fg=self.c_texto, troughcolor=self.c_card,
                 highlightthickness=0, bd=0).pack(side="left", padx=(2, 6))
        self.boton(val_ctrl, "📋 Copiar", self.c_btn_azul, self.copiar_reporte,
                   "Copia el reporte al portapapeles", padx=8).pack(side="right")

    # ------------------------------------------------------------------ atajos
    def configurar_atajos(self):
        self.root.bind("<Control-z>", lambda val_e: self.deshacer())
        self.root.bind("<Control-s>", lambda val_e: self.exportar_csv())
        self.root.bind("<Control-r>", lambda val_e: self.datos_aleatorios())
        self.root.bind("<F5>", lambda val_e: self.restaurar_ejemplo())
        self.root.bind("<Escape>", lambda val_e: (self.limpiar_resaltado(), self.limpiar_campos()))

    # ------------------------------------------------------------------ datos / edición
    def push_undo(self):
        self.historial.append([val_f[:] for val_f in self.platos_base])
        if len(self.historial) > 50:
            self.historial.pop(0)

    def deshacer(self):
        if not self.historial:
            self.status("ℹ️ No hay nada que deshacer.")
            return
        self.platos_base = self.historial.pop()
        self.resaltados = set()
        self.recalcular_todo()
        self.status("↶ Último cambio revertido.")

    def guardar_plato(self):
        val_nombre = self.ent_nombre.get().strip()
        if not val_nombre:
            messagebox.showwarning("Dato faltante", "Escribe el nombre del plato.")
            return
        try:
            val_precio = float(self.ent_precio.get().replace(",", "."))
            val_unidades = int(self.ent_unidades.get())
            if val_precio <= 0 or val_unidades < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de formato", "Ingresa un precio mayor a 0 y unidades enteras (>= 0).")
            return

        self.push_undo()
        val_actualizado = False
        for val_fila in self.platos_base:
            if val_fila[0].lower() == val_nombre.lower():
                val_fila[0], val_fila[1], val_fila[2] = val_nombre, val_precio, val_unidades
                val_actualizado = True
                break
        if not val_actualizado:
            self.platos_base.append([val_nombre, val_precio, val_unidades])

        self.limpiar_campos()
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"{'✏️ Plato actualizado' if val_actualizado else '➕ Plato añadido'}: {val_nombre}")

    def limpiar_campos(self):
        for val_e in (self.ent_nombre, self.ent_precio, self.ent_unidades):
            val_e.delete(0, tk.END)

    def nombres_seleccionados(self):
        return [self.tree.item(val_s, "values")[1] for val_s in self.tree.selection()]

    def eliminar_seleccionado(self):
        val_nombres = self.nombres_seleccionados()
        if not val_nombres:
            messagebox.showinfo("Sin selección", "Selecciona un plato de la tabla para eliminarlo.")
            return
        val_restantes = [val_p for val_p in self.platos_base if val_p[0] not in val_nombres]
        if not val_restantes:
            messagebox.showwarning("Mínimo requerido", "Debe quedar al menos 1 plato en el ranking.")
            return
        if len(val_nombres) > 1 and not messagebox.askyesno("Confirmar", f"¿Eliminar {len(val_nombres)} platos?"):
            return
        self.push_undo()
        self.platos_base = val_restantes
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🗑️ Eliminado(s): {', '.join(val_nombres)}")

    def restaurar_ejemplo(self):
        self.push_undo()
        self.platos_base = [val_fila[:] for val_fila in FIJO_PLATOS_INICIALES]
        self.resaltados = set()
        self.var_umbral.set("250")
        self.recalcular_todo()
        self.lbl_busqueda_vivo.config(text="Datos restaurados al ejemplo inicial.")
        self.status("↺ Ejemplo restaurado.")

    def datos_aleatorios(self):
        self.push_undo()
        val_k = random.randint(6, 9)
        val_nombres = random.sample(FIJO_POOL_PLATOS, val_k)
        self.platos_base = [
            [n, round(random.randint(16, 80) / 2, 1), random.randint(3, 25)] for n in val_nombres
        ]
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎲 Se generaron {val_k} platos al azar.")

    def importar_csv(self):
        val_ruta = filedialog.askopenfilename(title="Importar platos", filetypes=[("CSV", "*.csv"), ("Todos", "*.*")])
        if not val_ruta:
            return
        try:
            with open(val_ruta, newline="", encoding="utf-8-sig") as val_f:
                val_muestra = val_f.read(2048)
                val_f.seek(0)
                try:
                    val_dialecto = csv.Sniffer().sniff(val_muestra, delimiters=",;\t")
                except csv.Error:
                    val_dialecto = csv.excel
                val_nuevos = []
                for val_fila in csv.reader(val_f, val_dialecto):
                    if len(val_fila) < 3:
                        continue
                    try:
                        val_nuevos.append([val_fila[0].strip(), float(val_fila[1].replace(",", ".")), int(float(val_fila[2]))])
                    except ValueError:
                        continue  # encabezado u fila inválida
            if not val_nuevos:
                messagebox.showwarning("Importar", "No se encontraron filas válidas (Plato, Precio, Unidades).")
                return
            val_resp = messagebox.askyesnocancel("Importar", f"Se leyeron {len(val_nuevos)} platos.\n\n"
                                             "Sí = reemplazar los actuales\nNo = agregarlos a los actuales")
            if val_resp is None:
                return
            self.push_undo()
            if val_resp:
                self.platos_base = val_nuevos
            else:
                val_existentes = {val_p[0].lower(): val_p for val_p in self.platos_base}
                for n in val_nuevos:
                    if n[0].lower() in val_existentes:
                        val_existentes[n[0].lower()][1:] = n[1:]
                    else:
                        self.platos_base.append(n)
            self.resaltados = set()
            self.recalcular_todo()
            self.status(f"📂 Importados {len(val_nuevos)} platos desde {val_ruta.split('/')[-1]}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{err}")

    def exportar_csv(self):
        val_ruta = filedialog.asksaveasfilename(title="Exportar ranking", defaultextension=".csv",
                                            initialfile="ranking_platos.csv", filetypes=[("CSV", "*.csv")])
        if not val_ruta:
            return
        try:
            with open(val_ruta, "w", newline="", encoding="utf-8-sig") as val_f:
                val_w = csv.writer(val_f)
                val_w.writerow(["Puesto", "Plato", "Precio", "Unidades", "Ingreso"])
                for val_i, val_p in enumerate(self.ranking, 1):
                    val_w.writerow([val_i, val_p[0], f"{val_p[1]:.2f}", val_p[2], f"{val_p[3]:.2f}"])
            self.status(f"💾 Ranking exportado: {val_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def exportar_reporte(self):
        val_ruta = filedialog.asksaveasfilename(title="Exportar reporte", defaultextension=".txt",
                                            initialfile="reporte_ranking.txt", filetypes=[("Texto", "*.txt")])
        if not val_ruta:
            return
        try:
            with open(val_ruta, "w", encoding="utf-8") as val_f:
                val_f.write(self.reporte_plano)
            self.status(f"📝 Reporte exportado: {val_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def copiar_reporte(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.reporte_plano)
        self.status("📋 Reporte copiado al portapapeles.")

    # ------------------------------------------------------------------ selección / menú contextual
    def on_select_fila(self, val_event):
        val_sel = self.tree.selection()
        if not val_sel:
            return
        val_nombre = self.tree.item(val_sel[0], "values")[1]
        for val_p in self.platos_base:
            if val_p[0] == val_nombre:
                self.limpiar_campos()
                self.ent_nombre.insert(0, val_p[0])
                self.ent_precio.insert(0, str(val_p[1]))
                self.ent_unidades.insert(0, str(val_p[2]))
                break

    def doble_clic_fila(self, val_event):
        val_item = self.tree.identify_row(val_event.y)
        if val_item:
            self.resaltados = {int(val_item)}
            self.actualizar_tabla()
            self.dibujar_grafico()

    def menu_contextual(self, val_event):
        val_item = self.tree.identify_row(val_event.y)
        if val_item:
            if val_item not in self.tree.selection():
                self.tree.selection_set(val_item)
            self.menu_ctx.tk_popup(val_event.x_root, val_event.y_root)

    def ctx_cargar(self):
        self.on_select_fila(None)
        self.ent_nombre.focus_set()

    def ctx_resaltar(self):
        self.resaltados = {int(val_s) for val_s in self.tree.selection()}
        self.actualizar_tabla()
        self.dibujar_grafico()

    def ctx_copiar(self):
        val_nombres = self.nombres_seleccionados()
        if val_nombres:
            self.root.clipboard_clear()
            self.root.clipboard_append(val_nombres[0])
            self.status(f"📋 Copiado: {val_nombres[0]}")

    def limpiar_resaltado(self):
        self.resaltados = set()
        self.actualizar_tabla()
        self.dibujar_grafico()
        self.status("🧹 Resaltado limpiado.")

    # ------------------------------------------------------------------ umbral
    def aplicar_umbral(self):
        try:
            val_u = float(self.var_umbral.get().replace(",", "."))
            if val_u < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Umbral inválido", "Ingresa un número mayor o igual a 0.")
            self.var_umbral.set(f"{self.umbral_actual:g}")
            return
        self.umbral_actual = val_u
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎯 Umbral actualizado a S/ {val_u:.2f}")

    # ------------------------------------------------------------------ cálculo principal
    def recalcular_todo(self):
        self.detener_animacion(silencioso=True)

        # 1. Ingreso de cada plato: [nombre, precio, unidades, ingreso]
        self.original = [[n, val_pr, val_un, round(val_pr * val_un, 2)] for n, val_pr, val_un in self.platos_base]

        # 2. Burbuja con bandera (2 criterios), guardando los pasos
        self.frames = []
        self.ranking, self.comp, self.inter, self.pas = burbuja_bandera_dos_criterios(self.original, self.frames)

        # 3. Métricas generales
        n = len(self.ranking)
        self.ingreso_total = sum(val_p[3] for val_p in self.ranking)
        self.promedio = self.ingreso_total / n
        self.num_sobre_prom = sum(1 for val_p in self.ranking if val_p[3] > self.promedio)
        self.unidades_totales = sum(val_p[2] for val_p in self.ranking)
        self.mas_vendido = max(self.ranking, key=lambda val_x: val_x[2])

        # 4. Búsquedas secuenciales
        val_u = self.umbral_actual
        self.ejemplo_existente = self.ranking[0][0]
        self.p_ex, self.d_ex, self.pas_ex = busqueda_secuencial_nombre(self.ranking, self.ejemplo_existente)
        self.p_no, _, self.pas_no = busqueda_secuencial_nombre(self.ranking, "Plato Inexistente XYZ")
        self.p_u, self.d_u, self.pas_u = busqueda_secuencial_primer_menor_umbral(self.ranking, val_u)
        self.lista_u, _ = busqueda_secuencial_todos_menor_umbral(self.ranking, val_u)

        # 5. Escenarios extra: ya ordenado e invertido
        _, self.comp_ord, self.inter_ord, self.pas_ord = burbuja_bandera_dos_criterios(self.ranking)
        _, self.comp_inv, self.inter_inv, self.pas_inv = burbuja_bandera_dos_criterios(self.ranking[::-1])

        self.actualizar_tabla()
        self.actualizar_reporte()
        self.actualizar_traza()
        self.actualizar_estadisticas()
        self.dibujar_grafico()
        self.status(f"✅ {n} platos | Ingreso total S/ {self.ingreso_total:.2f} | "
                    f"{self.comp} comparaciones, {self.inter} intercambios, {self.pas} pasadas")

    # ------------------------------------------------------------------ tabla
    def actualizar_tabla(self):
        for val_item in self.tree.get_children():
            self.tree.delete(val_item)

        val_filtro = self.var_filtro.get().strip().lower()
        val_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for val_idx, val_p in enumerate(self.ranking, start=1):
            if val_filtro and val_filtro not in val_p[0].lower():
                continue
            val_dif = val_p[3] - self.promedio
            val_txt_dif = f"+S/{val_dif:.2f}" if val_dif >= 0 else f"-S/{abs(val_dif):.2f}"
            val_pct = val_p[3] / self.ingreso_total * 100 if self.ingreso_total else 0
            tags = ()
            if val_idx in self.resaltados:
                tags = ("destacado",)
            elif val_p[3] < self.umbral_actual:
                tags = ("bajo_umbral",)
            elif val_idx <= 3:
                tags = ("podio",)

            self.tree.insert(
                "", "end", iid=str(val_idx),
                values=(f"{val_medallas.get(val_idx, '')} #{val_idx}".strip(), val_p[0], f"S/ {val_p[1]:.2f}", val_p[2],
                        f"S/ {val_p[3]:.2f}", f"{val_pct:.1f}%", val_txt_dif),
                tags=tags)

    # ------------------------------------------------------------------ reporte
    def actualizar_reporte(self):
        n = len(self.ranking)
        val_u = self.umbral_actual
        val_R = []

        def h(val_t):
            val_R.append(("\n" + val_t + "\n", "h"))

        def l(val_t, val_tag="n"):
            val_R.append(("   " + val_t + "\n", val_tag))

        val_R.append((f"Reporte generado: {datetime.now():%d/%m/%Y %H:%M:%S}  |  Umbral: S/ {val_u:.2f}\n", "dim"))

        h("1️⃣ INGRESO POR PLATO (Precio × Unidades)")
        for val_p in self.ranking:
            l(f"• {val_p[0]}: S/ {val_p[1]:.2f} × {val_p[2]} = S/ {val_p[3]:.2f}")

        h("2️⃣ RANKING CON BURBUJA CON BANDERA (2 criterios)")
        l("Criterio 1: mayor ingreso (S/) | Criterio 2: más unidades vendidas.", "dim")
        val_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for val_i, val_p in enumerate(self.ranking, 1):
            l(f"{val_medallas.get(val_i, '  ')} #{val_i}  {val_p[0]} — S/ {val_p[3]:.2f} ({val_p[2]} u)")

        h("3️⃣ RESUMEN DE VENTAS")
        l(f"• Ingreso total: S/ {self.ingreso_total:.2f}")
        l(f"• Ingreso promedio por plato: S/ {self.promedio:.2f}")
        l(f"• Platos que superan el promedio: {self.num_sobre_prom} de {n}")
        l(f"• Unidades totales vendidas: {self.unidades_totales}")
        l(f"• Plato más vendido: {self.mas_vendido[0]} ({self.mas_vendido[2]} unidades)")

        h("4️⃣ BÚSQUEDA SECUENCIAL")
        l(f"• (a) Existe ('{self.d_ex[0]}'): Puesto #{self.p_ex} ({self.pas_ex} comparaciones)", "ok")
        l(f"• (a) No existe ('Plato Inexistente XYZ'): No encontrado ({self.pas_no} comparaciones)", "warn")
        if self.d_u:
            l(f"• (b) 1° con ingreso < S/ {val_u:.2f}: Puesto #{self.p_u} — {self.d_u[0]} "
              f"(S/ {self.d_u[3]:.2f}, en {self.pas_u} pasos)", "info")
            l(f"• Total de platos bajo el umbral: {len(self.lista_u)} de {n}")
        else:
            l(f"• (b) Ningún plato tiene ingreso < S/ {val_u:.2f} (revisados {self.pas_u})", "info")

        h("5️⃣ TRABAJO DEL ALGORITMO Y ESCENARIOS EXTRA")
        l(f"• Caso original: {self.comp} comp. | {self.inter} interc. | {self.pas} pasadas")
        l(f"• Ya ordenado:   {self.comp_ord} comp. | {self.inter_ord} interc. | {self.pas_ord} pasadas")
        l(f"• Invertido:     {self.comp_inv} comp. | {self.inter_inv} interc. | {self.pas_inv} pasadas")
        l(f"• Teoría con n = {n}: mejor caso {n - 1} comp.; peor caso {n * (n - 1) // 2} comp.", "dim")

        h("6️⃣ INTERPRETACIÓN DE RESULTADOS")
        val_lider = self.ranking[0]
        if val_lider[0] == self.mas_vendido[0]:
            l(f"• {val_lider[0]} lidera en ingresos y además es el más vendido: precio y demanda se refuerzan.")
        else:
            l(f"• El liderazgo de ingresos no coincide con el más vendido: {val_lider[0]} lidera con "
              f"S/ {val_lider[3]:.2f} (precio S/ {val_lider[1]:.2f}), mientras {self.mas_vendido[0]} vende más "
              f"unidades ({self.mas_vendido[2]}). Un precio mayor puede generar más caja con menos porciones.")
        l(f"• {self.num_sobre_prom} de {n} platos superan el promedio (S/ {self.promedio:.2f}); "
          f"el resto aporta menos de lo esperado.")
        l(f"• La bandera detiene el algoritmo apenas una pasada no hace intercambios: ya ordenado necesita solo "
          f"{self.comp_ord} comparaciones y {self.inter_ord} intercambios, mientras que invertido exige "
          f"{self.comp_inv} comparaciones y {self.inter_inv} intercambios.")
        if self.d_u:
            l(f"• La búsqueda secuencial recorre desde el puesto #1; como el ranking está ordenado, el primer "
              f"plato bajo S/ {val_u:.2f} marca el 'corte': desde el puesto #{self.p_u} todos quedan por debajo.")
        else:
            l(f"• Todos los platos alcanzan S/ {val_u:.2f}: la búsqueda recorrió los {n} elementos sin hallar corte.")

        self.escribir(self.txt_reporte, val_R)
        self.reporte_plano = "".join(val_t for val_t, _ in val_R)

    # ------------------------------------------------------------------ paso a paso
    def actualizar_traza(self):
        val_R = [("Burbuja con bandera sobre los datos en el orden en que fueron ingresados.\n"
              "Se compara (ingreso, unidades) del par j y j+1; si el de la izquierda es MENOR, se intercambian.\n", "dim")]
        val_pasadas = {}
        for val_arr, val_j, val_cambio, val_pas in self.frames[1:]:
            val_pasadas.setdefault(val_pas, []).append((val_arr, val_j, val_cambio))

        for val_pas, val_eventos in val_pasadas.items():
            val_R.append((f"\nPASADA {val_pas}\n", "h"))
            val_hubo = False
            for val_arr, val_j, val_cambio in val_eventos:
                val_a, val_b = (val_arr[val_j + 1], val_arr[val_j]) if val_cambio else (val_arr[val_j], val_arr[val_j + 1])  # estado ANTES de comparar
                val_txt = (f"   j={val_j}: {val_a[0]} (S/{val_a[3]:.0f}, {val_a[2]}u)  vs  {val_b[0]} (S/{val_b[3]:.0f}, {val_b[2]}u)  → "
                       f"{'INTERCAMBIA' if val_cambio else 'no cambia'}\n")
                val_R.append((val_txt, "warn" if val_cambio else "n"))
                val_hubo = val_hubo or val_cambio
            if val_hubo:
                val_R.append(("   🚩 bandera = VERDADERA → continúa otra pasada\n", "info"))
            else:
                val_R.append(("   🏁 bandera = FALSA (sin intercambios) → el algoritmo se detiene\n", "ok"))
            val_R.append(("   Orden: " + " > ".join(val_p[0] for val_p in val_eventos[-1][0]) + "\n", "dim"))

        val_R.append((f"\nTOTAL: {self.comp} comparaciones | {self.inter} intercambios | {self.pas} pasadas\n", "h"))
        self.escribir(self.txt_traza, val_R)

    # ------------------------------------------------------------------ estadísticas
    def actualizar_estadisticas(self):
        n = len(self.ranking)
        val_ingresos = [val_p[3] for val_p in self.ranking]
        val_mediana = statistics.median(val_ingresos)
        val_desv = statistics.pstdev(val_ingresos) if n > 1 else 0.0
        val_cv = val_desv / self.promedio * 100 if self.promedio else 0
        val_precio_prom = sum(val_p[1] for val_p in self.ranking) / n
        val_ticket = self.ingreso_total / self.unidades_totales if self.unidades_totales else 0
        val_mayor, val_menor = self.ranking[0], self.ranking[-1]

        val_acum, val_k80 = 0.0, 0
        for val_p in self.ranking:
            val_acum += val_p[3]
            val_k80 += 1
            if self.ingreso_total and val_acum >= 0.8 * self.ingreso_total:
                break
        val_top3 = sum(val_p[3] for val_p in self.ranking[:3])
        val_pct3 = val_top3 / self.ingreso_total * 100 if self.ingreso_total else 0
        val_menos_vendido = min(self.ranking, key=lambda val_x: val_x[2])

        val_R = [("📈 ESTADÍSTICAS DEL MENÚ\n", "h"),
             (f"\n• Platos en el ranking: {n}\n"
              f"• Mayor ingreso: {val_mayor[0]} (S/ {val_mayor[3]:.2f})\n"
              f"• Menor ingreso: {val_menor[0]} (S/ {val_menor[3]:.2f})\n"
              f"• Rango de ingresos: S/ {val_mayor[3] - val_menor[3]:.2f}\n"
              f"• Mediana de ingresos: S/ {val_mediana:.2f}\n"
              f"• Desviación estándar: S/ {val_desv:.2f}  (coef. de variación {val_cv:.1f}%)\n", "n"),
             ("\n💰 PRECIOS Y VENTAS\n", "h"),
             (f"\n• Precio promedio (simple): S/ {val_precio_prom:.2f}\n"
              f"• Precio promedio ponderado por unidad vendida: S/ {val_ticket:.2f}\n"
              f"• Unidades promedio por plato: {self.unidades_totales / n:.1f}\n"
              f"• Menos vendido: {val_menos_vendido[0]} ({val_menos_vendido[2]} u)\n", "n"),
             ("\n🎯 CONCENTRACIÓN (Pareto)\n", "h"),
             (f"\n• El Top 3 aporta el {val_pct3:.1f}% del ingreso total.\n"
              f"• Se necesitan {val_k80} de {n} platos para alcanzar el 80% del ingreso.\n", "n"),
             (f"\n• Platos bajo el umbral (S/ {self.umbral_actual:.2f}): {len(self.lista_u)} de {n}\n", "info")]
        self.escribir(self.txt_stats, val_R)

    # ------------------------------------------------------------------ gráfico
    def dibujar_grafico(self):
        val_c = self.canvas
        val_c.delete("all")
        self.barras = []
        val_w, h = val_c.winfo_width(), val_c.winfo_height()
        val_data = self.anim_data if self.anim_data is not None else self.ranking
        if val_w < 150 or h < 110 or not val_data:
            return

        val_idx = 3 if self.var_metrica.get() == "ingreso" else 2
        val_simb = "S/" if val_idx == 3 else ""
        val_vals = [val_p[val_idx] for val_p in val_data]
        val_prom = sum(val_vals) / len(val_vals)
        val_u = self.umbral_actual
        val_max_val = max(max(val_vals), val_prom, val_u if val_idx == 3 else 0, 1.0)

        val_ml, val_mr, val_ms, val_mi = 52, 20, 26, 46
        val_aw = max(val_w - val_ml - val_mr, 60)
        val_ah = max(h - val_ms - val_mi, 40)
        val_y_base = val_ms + val_ah

        # Cuadrícula y eje Y
        for val_k in range(5):
            val_v = val_max_val * val_k / 4
            val_y = val_y_base - (val_v / val_max_val) * val_ah
            val_c.create_line(val_ml, val_y, val_w - val_mr, val_y, fill="#2E2766")
            val_c.create_text(val_ml - 6, val_y, text=f"{val_v:.0f}", anchor="e", fill="#8B8FC7", font=("Segoe UI", 8))

        val_titulo = "Ingreso por plato (S/)" if val_idx == 3 else "Unidades vendidas"
        if self.animando:
            val_titulo += "  •  ANIMACIÓN (orden de ingreso → ordenado)"
        val_c.create_text(val_ml, 10, text=val_titulo, anchor="w", fill=self.c_lavanda, font=("Segoe UI", 8.5, "bold"))

        # Línea de promedio
        val_y_prom = val_y_base - (val_prom / val_max_val) * val_ah
        val_c.create_line(val_ml - 5, val_y_prom, val_w - val_mr, val_y_prom, fill="#F472B6", dash=(5, 4), width=1.8)
        val_c.create_text(val_w - val_mr - 4, val_y_prom - 9, text=f"Prom: {val_simb}{val_prom:.0f}", anchor="e",
                      fill="#F9A8D4", font=("Segoe UI", 8, "bold"))

        # Línea de umbral (solo ingreso)
        if val_idx == 3:
            val_y_u = val_y_base - (val_u / val_max_val) * val_ah
            val_c.create_line(val_ml - 5, val_y_u, val_w - val_mr, val_y_u, fill="#7DD3FC", dash=(2, 3), width=1.5)
            val_c.create_text(val_ml + 4, val_y_u - 9, text=f"Umbral: S/{val_u:.0f}", anchor="w",
                          fill="#7DD3FC", font=("Segoe UI", 8, "bold"))

        n = len(val_data)
        val_hueco = val_aw / n
        val_ancho = max(min(val_hueco * 0.62, 68), 16)
        for val_i, val_p in enumerate(val_data):
            val_cx = val_ml + val_i * val_hueco + val_hueco / 2
            val_x0, val_x1 = val_cx - val_ancho / 2, val_cx + val_ancho / 2
            val_alto = (val_p[val_idx] / val_max_val) * val_ah
            val_y0 = val_y_base - val_alto

            if self.animando and self.anim_hl and self.anim_hl[0] is not None and val_i in (self.anim_hl[0], self.anim_hl[0] + 1):
                val_fill_c, val_out_c = ("#F472B6", "#FDF2F8") if self.anim_hl[1] else ("#38BDF8", "#E0F2FE")
            elif not self.animando and (val_i + 1) in self.resaltados:
                val_fill_c, val_out_c = "#A855F7", "#FEF08A"
            elif val_idx == 3 and val_p[3] < val_u:
                val_fill_c, val_out_c = "#7C3AED", "#DDD6FE"
            else:
                val_fill_c, val_out_c = "#3B82F6", "#BFDBFE"

            val_c.create_rectangle(val_x0, val_y0, val_x1, val_y_base, fill=val_fill_c, outline=val_out_c, width=1.5)
            val_c.create_text(val_cx, val_y0 - 10, text=f"{val_simb}{val_p[val_idx]:.0f}", fill="white", font=("Segoe UI", 8.5, "bold"))
            val_etiqueta = val_p[0] if len(val_p[0]) <= 10 else val_p[0][:9] + "…"
            val_c.create_text(val_cx, val_y_base + 13, text=val_etiqueta, fill=self.c_lavanda, font=("Segoe UI", 8.5))
            if not self.animando:
                val_med = {0: "🥇", 1: "🥈", 2: "🥉"}.get(val_i, f"#{val_i + 1}")
                val_c.create_text(val_cx, val_y_base + 30, text=val_med, fill="#FDE68A", font=("Segoe UI", 9))
            self.barras.append((val_x0, val_x1, val_i))

    def click_grafico(self, val_event):
        if self.animando or self.anim_data is not None:
            return
        for val_x0, val_x1, val_i in self.barras:
            if val_x0 <= val_event.x <= val_x1:
                val_p = self.ranking[val_i]
                self.resaltados = {val_i + 1}
                self.actualizar_tabla()
                self.dibujar_grafico()
                self.status(f"⭐ #{val_i + 1} {val_p[0]} — S/ {val_p[3]:.2f} ({val_p[2]} unidades)")
                return

    # ------------------------------------------------------------------ animación
    def toggle_animacion(self):
        if self.animando:
            self.detener_animacion()
            return
        if len(self.frames) < 2:
            self.status("ℹ️ Se necesitan al menos 2 platos para animar.")
            return
        self.resaltados = set()
        self.actualizar_tabla()
        self.animando = True
        self.anim_i = 0
        self.btn_anim.config(text="⏹ Detener animación")
        self.nb.select(self.tab_traza)
        self.paso_animacion()

    def paso_animacion(self):
        if not self.animando:
            return
        if self.anim_i >= len(self.frames):
            self.detener_animacion()
            self.status("🎉 Animación completada: el ranking quedó ordenado.")
            return
        val_arr, val_j, val_cambio, val_pas = self.frames[self.anim_i]
        self.anim_data = val_arr
        self.anim_hl = (val_j, val_cambio)
        self.dibujar_grafico()
        if val_j is None:
            self.status("▶ Datos en el orden original (sin ordenar)…")
        else:
            val_a, val_b = val_arr[val_j], val_arr[val_j + 1]
            self.status(f"🫧 Pasada {val_pas}, j={val_j}: comparando {val_arr[val_j][0]} y {val_arr[val_j + 1][0]} → "
                        f"{'INTERCAMBIO' if val_cambio else 'sin cambio'}")
        self.anim_i += 1
        self.anim_job = self.root.after(self.var_vel.get(), self.paso_animacion)

    def detener_animacion(self, silencioso=False):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        val_was = self.animando
        self.animando = False
        self.anim_data = None
        self.anim_hl = None
        self.btn_anim.config(text="▶ Animar burbuja")
        if val_was and not silencioso:
            self.dibujar_grafico()
            self.status("⏹ Animación detenida.")

    # ------------------------------------------------------------------ búsquedas interactivas
    def buscar_plato_interactivo(self):
        val_nombre = self.ent_buscar.get().strip()
        if not val_nombre:
            messagebox.showinfo("Búsqueda", "Escribe un nombre de plato para buscar.")
            return
        val_puesto, val_plato, val_pasos = busqueda_secuencial_nombre(self.ranking, val_nombre)
        if val_puesto is not None:
            self.resaltados = {val_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"✅ '{val_plato[0]}' está en el Puesto #{val_puesto} (Ingreso: S/ {val_plato[3]:.2f}, {val_pasos} pasos).")
        else:
            self.resaltados = set()
            val_sugeridos = difflib.get_close_matches(val_nombre, [val_p[0] for val_p in self.ranking], n=2, cutoff=0.5)
            val_extra = f" ¿Quisiste decir: {' o '.join(val_sugeridos)}?" if val_sugeridos else ""
            self.lbl_busqueda_vivo.config(
                text=f"❌ '{val_nombre}' no existe en el ranking ({val_pasos} pasos secuenciales).{val_extra}")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if val_puesto is not None and self.tree.exists(str(val_puesto)):
            self.tree.see(str(val_puesto))

    def buscar_menor_umbral_interactivo(self):
        self.aplicar_umbral_silencioso()
        val_u = self.umbral_actual
        val_puesto, val_plato, val_pasos = busqueda_secuencial_primer_menor_umbral(self.ranking, val_u)
        if val_puesto is not None:
            self.resaltados = {val_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"🎯 1° < S/{val_u:.0f}: Puesto #{val_puesto} — {val_plato[0]} (S/ {val_plato[3]:.2f}, en {val_pasos} pasos).")
        else:
            self.resaltados = set()
            self.lbl_busqueda_vivo.config(text=f"ℹ️ Todos los platos tienen ingreso ≥ S/ {val_u:.2f} ({val_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if val_puesto is not None and self.tree.exists(str(val_puesto)):
            self.tree.see(str(val_puesto))

    def buscar_todos_menor_umbral(self):
        self.aplicar_umbral_silencioso()
        val_u = self.umbral_actual
        val_lista, val_pasos = busqueda_secuencial_todos_menor_umbral(self.ranking, val_u)
        self.resaltados = {val_pu for val_pu, _ in val_lista}
        if val_lista:
            val_nombres = ", ".join(f"#{val_pu} {val_p[0]}" for val_pu, val_p in val_lista)
            self.lbl_busqueda_vivo.config(text=f"📉 {len(val_lista)} plato(s) < S/{val_u:.0f} ({val_pasos} pasos): {val_nombres}")
        else:
            self.lbl_busqueda_vivo.config(text=f"✅ Ningún plato está por debajo de S/ {val_u:.2f} ({val_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()

    def aplicar_umbral_silencioso(self):
        """Si el usuario cambió el umbral sin pulsar 'Aplicar', lo toma antes de buscar."""
        try:
            val_u = float(self.var_umbral.get().replace(",", "."))
            if val_u >= 0 and val_u != self.umbral_actual:
                self.umbral_actual = val_u
                self.recalcular_todo()
        except ValueError:
            self.var_umbral.set(f"{self.umbral_actual:g}")


if __name__ == "__main__":
    val_root = tk.Tk()
    val_app = AppRankingPlatosDinamico(val_root)
    val_root.mainloop()
