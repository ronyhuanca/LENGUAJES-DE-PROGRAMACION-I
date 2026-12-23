import tkinter as tk
from tkinter import messagebox, ttk


FIJO_PALETA_PASTEL_N = {
    1: ("#FFE4EC", "#D97B9B"),   # Rosa chicle pastel
    2: ("#E8F6FF", "#6BA5CC"),   # Celeste pastel
    3: ("#F3E8FF", "#9E78C9"),   # Lavanda pastel
    4: ("#FFF3D6", "#D4A34A"),   # Durazno / mantequilla pastel
    5: ("#E6F9F0", "#4FA882"),   # Menta pastel
    6: ("#FFEAD9", "#D98A54"),   # Coral suave pastel
    7: ("#ECEEFF", "#7782D1"),   # Lila azulado pastel
    8: ("#F9E6F7", "#C46EC0"),   # Orquídea pastel
    9: ("#E6FAF8", "#4AA89F"),   # Turquesa pastel
    10: ("#FFF0F6", "#D66898"),  # Fresa pastel
}


def construir_arbol_traza(val_n, val_nivel=0, val_padre_id=None, val_paso_ref=None, eventos=None, nodos=None):
    if val_paso_ref is None:
        val_paso_ref = [0]
    if eventos is None:
        eventos = []
    if nodos is None:
        nodos = []

    val_nodo_id = len(nodos)
    val_nodo = {
        "id": val_nodo_id,
        "n": val_n,
        "nivel": val_nivel,
        "padre": val_padre_id,
        "izq": None,
        "der": None,
        "valor": None,
        "estado": "pendiente",  # pendiente | activo | resuelto
        "x": 0.0,
        "y": 0.0,
    }
    nodos.append(val_nodo)

    val_paso_ref[0] += 1
    val_sangria = "  " * val_nivel
    eventos.append({
        "paso": val_paso_ref[0],
        "nodo_id": val_nodo_id,
        "llamada": f"esc({val_n})",
        "detalle": f"{val_sangria}Llamada a esc({val_n})",
        "explicacion": f"Se llama a esc({val_n}) en el nivel {val_nivel}.",
        "retorno": "Esperando...",
        "tipo": "call",
    })

    if val_n == 1:
        val_nodo["valor"] = 1
        val_paso_ref[0] += 1
        eventos.append({
            "paso": val_paso_ref[0],
            "nodo_id": val_nodo_id,
            "llamada": f"esc({val_n})",
            "detalle": f"{val_sangria}Caso base n = 1 -> 1",
            "explicacion": "Caso base: esc(1) devuelve 1.",
            "retorno": "1",
            "tipo": "base",
        })
        return 1, val_nodo_id

    if val_n == 2:
        val_nodo["valor"] = 2
        val_paso_ref[0] += 1
        eventos.append({
            "paso": val_paso_ref[0],
            "nodo_id": val_nodo_id,
            "llamada": f"esc({val_n})",
            "detalle": f"{val_sangria}Caso base n = 2 -> 2",
            "explicacion": "Caso base: esc(2) devuelve 2.",
            "retorno": "2",
            "tipo": "base",
        })
        return 2, val_nodo_id

    val_val_izq, val_id_izq = construir_arbol_traza(val_n - 1, val_nivel + 1, val_nodo_id, val_paso_ref, eventos, nodos)
    val_val_der, val_id_der = construir_arbol_traza(val_n - 2, val_nivel + 1, val_nodo_id, val_paso_ref, eventos, nodos)

    val_nodo["izq"] = val_id_izq
    val_nodo["der"] = val_id_der

    val_total = val_val_izq + val_val_der
    val_nodo["valor"] = val_total

    val_paso_ref[0] += 1
    eventos.append({
        "paso": val_paso_ref[0],
        "nodo_id": val_nodo_id,
        "llamada": f"esc({val_n})",
        "detalle": f"{val_sangria}esc({val_n - 1}) + esc({val_n - 2}) = {val_val_izq} + {val_val_der}",
        "explicacion": f"esc({val_n}) suma esc({val_n - 1}) [{val_val_izq}] + esc({val_n - 2}) [{val_val_der}] = {val_total}.",
        "retorno": str(val_total),
        "tipo": "return",
    })
    return val_total, val_nodo_id


def calcular_posiciones_separadas(nodos, val_sep_h=126, val_alto_nivel=122, val_margen_x=80, val_margen_top=64):
    """
    Asigna coordenadas x e y garantizando al menos `sep_h` píxeles entre nodos
    adyacentes en cada nivel y centrando cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 860, 480

    val_contador_hoja = [0]

    def asignar_x_inorder(val_idx):
        val_nd = nodos[val_idx]
        izq = val_nd["izq"]
        der = val_nd["der"]

        if izq is not None:
            asignar_x_inorder(izq)

        if izq is None and der is None:
            val_nd["x"] = val_contador_hoja[0] * val_sep_h
            val_contador_hoja[0] += 1
        elif izq is not None and der is not None:
            val_nd["x"] = (nodos[izq]["x"] + nodos[der]["x"]) / 2.0
        elif izq is not None:
            val_nd["x"] = nodos[izq]["x"]
        else:
            val_nd["x"] = nodos[der]["x"]

        if der is not None:
            asignar_x_inorder(der)

    asignar_x_inorder(0)

    val_niveles = sorted(set(val_nd["nivel"] for val_nd in nodos))
    for val_niv in val_niveles:
        val_en_nivel = sorted([val_nd for val_nd in nodos if val_nd["nivel"] == val_niv], key=lambda val_d: val_d["x"])
        for val_i in range(1, len(val_en_nivel)):
            val_min_x = val_en_nivel[val_i - 1]["x"] + val_sep_h
            if val_en_nivel[val_i]["x"] < val_min_x:
                val_en_nivel[val_i]["x"] = val_min_x

    for val_niv in reversed(val_niveles):
        for val_nd in nodos:
            if val_nd["nivel"] == val_niv:
                izq, der = val_nd["izq"], val_nd["der"]
                if izq is not None and der is not None:
                    val_nd["x"] = (nodos[izq]["x"] + nodos[der]["x"]) / 2.0
                elif izq is not None:
                    val_nd["x"] = nodos[izq]["x"]
                elif der is not None:
                    val_nd["x"] = nodos[der]["x"]

    for val_niv in val_niveles:
        val_en_nivel = sorted([val_nd for val_nd in nodos if val_nd["nivel"] == val_niv], key=lambda val_d: val_d["x"])
        for val_i in range(1, len(val_en_nivel)):
            if val_en_nivel[val_i]["x"] - val_en_nivel[val_i - 1]["x"] < val_sep_h:
                val_en_nivel[val_i]["x"] = val_en_nivel[val_i - 1]["x"] + val_sep_h

    val_min_x = min(val_nd["x"] for val_nd in nodos)
    for val_nd in nodos:
        val_nd["x"] = val_nd["x"] - val_min_x + val_margen_x
        val_nd["y"] = val_margen_top + val_nd["nivel"] * val_alto_nivel

    val_max_x = max(val_nd["x"] for val_nd in nodos)
    val_max_y = max(val_nd["y"] for val_nd in nodos)

    val_ancho_total = int(val_max_x + val_margen_x + 40)
    val_alto_total = int(val_max_y + 92)
    return val_ancho_total, val_alto_total


class AppEscaleraFemenina:
    def __init__(self, val_root):
        self.root = val_root
        self.root.title("Escalera Recursiva esc(n) — Arrastrar, Zoom y Colores Pastel")
        self.root.geometry("1260x780")
        self.root.minsize(1000, 650)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#D94E86"
        self.accent_dark = "#8E2452"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.eventos = []
        self.nodos = []
        self.ancho_arbol = 860
        self.alto_arbol = 480
        self.indice_paso = -1
        self.auto_job = None
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4

        # Desplazamiento libre con el mouse (pan)
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None
        self._arrastrando = False

        self._configurar_estilos()
        self._construir_ui()
        self.generar_traza(n_inicial=6)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Rosa.TButton",
            background=self.accent,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0,
        )
        style.map("Rosa.TButton", background=[("active", self.accent_dark)])

        style.configure(
            "Suave.TButton",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6),
            borderwidth=1,
            relief="solid",
        )
        style.map("Suave.TButton", background=[("active", "#F8CFE0")])

        style.configure(
            "Traza.Treeview",
            background="#FFFFFF",
            foreground=self.text_main,
            fieldbackground="#FFFFFF",
            rowheight=27,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        val_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        val_header.pack(fill="x")

        tk.Label(
            val_header,
            text="✨ Función Recursiva esc(n) — Mover, Zoom y Colores Pastel",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            val_header,
            text="Resultado: —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        val_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        val_controls.pack(fill="x")

        tk.Label(
            val_controls,
            text="Valor de n (1–10):",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="6")
        val_spin = tk.Spinbox(
            val_controls,
            from_=1,
            to=10,
            width=5,
            textvariable=self.var_n,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
        )
        val_spin.pack(side="left", padx=(8, 12))

        ttk.Button(val_controls, text="Generar", style="Rosa.TButton", command=self.on_generar).pack(side="left", padx=4)
        ttk.Button(val_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=4)
        ttk.Button(val_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=4)
        self.btn_auto = ttk.Button(val_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=4)
        ttk.Button(val_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=4)

        self.btn_zoom = ttk.Button(val_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista_canvas)
        self.btn_zoom.pack(side="left", padx=(10, 4))

        self.lbl_paso = tk.Label(
            val_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        val_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        val_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        val_left_card = tk.Frame(val_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        val_body.add(val_left_card, stretch="always", minsize=560)

        val_top_left = tk.Frame(val_left_card, bg=self.bg_card, padx=12, pady=8)
        val_top_left.pack(fill="x")

        tk.Label(
            val_top_left,
            text="🌸 Árbol Pastel (Arrastra para mover · Rueda para zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        val_leyenda = tk.Frame(val_top_left, bg=self.bg_card)
        val_leyenda.pack(side="right")
        self._agregar_muestra_pastel(val_leyenda, 1, "n=1")
        self._agregar_muestra_pastel(val_leyenda, 2, "n=2")
        self._agregar_muestra_pastel(val_leyenda, 3, "n=3")
        self._agregar_muestra_pastel(val_leyenda, 4, "n=4")
        self._agregar_muestra_pastel(val_leyenda, 5, "n=5")
        self._agregar_muestra_pastel(val_leyenda, 6, "n≥6")

        val_canvas_wrap = tk.Frame(val_left_card, bg=self.bg_card)
        val_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(val_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        val_scroll_x = ttk.Scrollbar(val_canvas_wrap, orient="horizontal", command=self._on_scroll_x)
        val_scroll_y = ttk.Scrollbar(val_canvas_wrap, orient="vertical", command=self._on_scroll_y)
        self.canvas.configure(xscrollcommand=val_scroll_x.set, yscrollcommand=val_scroll_y.set)

        val_scroll_y.pack(side="right", fill="y")
        val_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_arbol(self._id_nodo_enfocado()))
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda val_e: self._aplicar_zoom(1.12, val_e.x, val_e.y))
        self.canvas.bind("<Button-5>", lambda val_e: self._aplicar_zoom(1 / 1.12, val_e.x, val_e.y))

        # Arrastrar con clic izquierdo o clic central
        for val_seq_press in ("<ButtonPress-1>", "<ButtonPress-2>"):
            self.canvas.bind(val_seq_press, self._on_drag_start)
        for val_seq_motion in ("<B1-Motion>", "<B2-Motion>"):
            self.canvas.bind(val_seq_motion, self._on_drag_move)
        for val_seq_release in ("<ButtonRelease-1>", "<ButtonRelease-2>"):
            self.canvas.bind(val_seq_release, self._on_drag_end)

        self.lbl_explicacion = tk.Label(
            val_left_card,
            text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        val_right_panel = tk.Frame(val_body, bg=self.bg_main)
        val_body.add(val_right_panel, stretch="never", minsize=400)

        val_reglas_card = tk.Frame(
            val_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        val_reglas_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            val_reglas_card,
            text="Definición esc(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            val_reglas_card,
            text="• n == 1 → 1  (caso base)\n• n == 2 → 2  (caso base)\n• n > 2  → esc(n - 1) + esc(n - 2)",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        val_tabla_card = tk.Frame(val_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        val_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            val_tabla_card,
            text="📋 Tabla de Prueba de Escritorio",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        val_cols = ("paso", "llamada", "detalle", "retorno")
        self.tree = ttk.Treeview(val_tabla_card, columns=val_cols, show="headings", style="Traza.Treeview")
        self.tree.heading("paso", text="#")
        self.tree.heading("llamada", text="Llamada")
        self.tree.heading("detalle", text="Operación / Nivel")
        self.tree.heading("retorno", text="Retorno")

        self.tree.column("paso", width=40, anchor="center")
        self.tree.column("llamada", width=74, anchor="center")
        self.tree.column("detalle", width=195, anchor="w")
        self.tree.column("retorno", width=85, anchor="center")

        val_tree_scroll = ttk.Scrollbar(val_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=val_tree_scroll.set)
        val_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _agregar_muestra_pastel(self, val_parent, val_n_clave, val_texto):
        fill, val_border = FIJO_PALETA_PASTEL_N[val_n_clave]
        val_item = tk.Frame(val_parent, bg=self.bg_card)
        val_item.pack(side="left", padx=4)
        val_c = tk.Canvas(val_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        val_c.pack(side="left", padx=(0, 2))
        val_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=val_border, width=1.5)
        tk.Label(val_item, text=val_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def _on_drag_start(self, val_event):
        self._drag_last_x = val_event.x
        self._drag_last_y = val_event.y
        self._arrastrando = True
        self.canvas.configure(cursor="hand2")

    def _on_drag_move(self, val_event):
        if not self._arrastrando or self._drag_last_x is None or self._drag_last_y is None:
            return
        val_dx = val_event.x - self._drag_last_x
        val_dy = val_event.y - self._drag_last_y
        self._drag_last_x = val_event.x
        self._drag_last_y = val_event.y
        self.pan_x += val_dx
        self.pan_y += val_dy
        self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_drag_end(self, _event):
        self._arrastrando = False
        self._drag_last_x = None
        self._drag_last_y = None
        self.canvas.configure(cursor="fleur")

    def _on_scroll_x(self, *val_args):
        if val_args[0] == "moveto":
            val_frac = float(val_args[1])
            val_cw = max(1.0, float(self.canvas.winfo_width()))
            val_total_w = max(val_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -val_frac * max(0.0, val_total_w - val_cw)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif val_args[0] == "scroll":
            val_paso = float(val_args[1]) * (90.0 if val_args[2] == "units" else 260.0)
            self.pan_x -= val_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_scroll_y(self, *val_args):
        if val_args[0] == "moveto":
            val_frac = float(val_args[1])
            val_ch = max(1.0, float(self.canvas.winfo_height()))
            val_total_h = max(val_ch, self.alto_arbol * self.zoom)
            self.pan_y = -val_frac * max(0.0, val_total_h - val_ch)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif val_args[0] == "scroll":
            val_paso = float(val_args[1]) * (90.0 if val_args[2] == "units" else 260.0)
            self.pan_y -= val_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_mousewheel(self, val_event):
        if val_event.delta > 0:
            self._aplicar_zoom(1.12, val_event.x, val_event.y)
        elif val_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, val_event.x, val_event.y)

    def _aplicar_zoom(self, val_factor, val_cx_screen=None, val_cy_screen=None):
        val_nuevo_zoom = max(self.zoom_min, min(self.zoom_max, self.zoom * val_factor))
        if abs(val_nuevo_zoom - self.zoom) < 1e-4:
            return

        if val_cx_screen is not None and val_cy_screen is not None:
            val_ratio = val_nuevo_zoom / self.zoom
            # Ajustar pan_x / pan_y para que el punto bajo el cursor permanezca fijo
            self.pan_x = val_cx_screen - (val_cx_screen - self.pan_x) * val_ratio
            self.pan_y = val_cy_screen - (val_cy_screen - self.pan_y) * val_ratio

        self.zoom = val_nuevo_zoom
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def resetear_vista_canvas(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def on_generar(self):
        self._detener_auto()
        try:
            val_n = int(self.var_n.get())
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número entero entre 1 y 10.")
            return

        if not (1 <= val_n <= 10):
            messagebox.showwarning("Fuera de rango", "Ingresa un valor de n entre 1 y 10.")
            return

        self.pan_x = 0.0
        self.pan_y = 0.0
        self.generar_traza(val_n)

    def generar_traza(self, n_inicial):
        self.eventos = []
        self.nodos = []
        val_resultado_final, _ = construir_arbol_traza(n_inicial, eventos=self.eventos, nodos=self.nodos)
        self.ancho_arbol, self.alto_arbol = calcular_posiciones_separadas(self.nodos)

        self.lbl_resultado.config(text=f"Resultado esc({n_inicial}) = {val_resultado_final}")

        for val_item in self.tree.get_children():
            self.tree.delete(val_item)

        for val_ev in self.eventos:
            self.tree.insert(
                "",
                "end",
                iid=str(val_ev["paso"]),
                values=(val_ev["paso"], val_ev["llamada"], val_ev["detalle"], val_ev["retorno"]),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _reset_estados_nodos(self):
        for val_nd in self.nodos:
            val_nd["estado"] = "pendiente"

    def _id_nodo_enfocado(self):
        if 0 <= self.indice_paso < len(self.eventos):
            return self.eventos[self.indice_paso]["nodo_id"]
        return None

    def _actualizar_vista(self):
        self._reset_estados_nodos()

        for val_i in range(self.indice_paso + 1):
            val_ev = self.eventos[val_i]
            val_nd = self.nodos[val_ev["nodo_id"]]
            if val_ev["tipo"] in ("base", "return"):
                val_nd["estado"] = "resuelto"
            elif val_nd["estado"] != "resuelto":
                val_nd["estado"] = "activo"

        val_total_pasos = len(self.eventos)
        val_actual_num = self.indice_paso + 1
        self.lbl_paso.config(text=f"Paso {val_actual_num} / {val_total_pasos}")

        if 0 <= self.indice_paso < val_total_pasos:
            val_ev_actual = self.eventos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {val_ev_actual['paso']}: {val_ev_actual['explicacion']}")
            iid = str(val_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_arbol(self._id_nodo_enfocado())

    def _colores_nodo_pastel(self, val_nd, val_es_enfocado):
        val_fill_pastel, val_border_pastel = FIJO_PALETA_PASTEL_N.get(val_nd["n"], ("#FDE8EF", "#C96A92"))

        if val_es_enfocado:
            return val_fill_pastel, self.accent_dark, max(2.0, 3.5 * self.zoom)
        if val_nd["estado"] == "pendiente":
            return "#FFFDFE", val_border_pastel, max(1.0, 1.5 * self.zoom)
        return val_fill_pastel, val_border_pastel, max(1.2, 2.2 * self.zoom)

    def _dibujar_caja_nodo(self, val_x, val_y, val_w, val_h, fill, outline, width):
        val_r = max(4.0, 10.0 * self.zoom)
        val_x0, val_y0, val_x1, val_y1 = val_x - val_w / 2, val_y - val_h / 2, val_x + val_w / 2, val_y + val_h / 2
        val_puntos = [
            val_x0 + val_r, val_y0,
            val_x1 - val_r, val_y0,
            val_x1, val_y0,
            val_x1, val_y0 + val_r,
            val_x1, val_y1 - val_r,
            val_x1, val_y1,
            val_x1 - val_r, val_y1,
            val_x0 + val_r, val_y1,
            val_x0, val_y1,
            val_x0, val_y1 - val_r,
            val_x0, val_y0 + val_r,
            val_x0, val_y0,
        ]
        self.canvas.create_polygon(val_puntos, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_arbol(self, val_id_enfocado):
        self.canvas.delete("all")
        if not self.nodos:
            return

        val_z = self.zoom
        val_cw = max(1.0, float(self.canvas.winfo_width()))
        val_ch = max(1.0, float(self.canvas.winfo_height()))
        val_ancho_escalado = self.ancho_arbol * val_z
        val_alto_escalado = self.alto_arbol * val_z

        val_base_center_x = max(0.0, (val_cw - val_ancho_escalado) / 2.0)
        val_ox = val_base_center_x + self.pan_x
        val_oy = self.pan_y

        val_tam_nivel = max(6, int(round(8 * val_z)))
        val_niveles = sorted(set(val_nd["nivel"] for val_nd in self.nodos))
        for val_niv in val_niveles:
            val_y_niv = next(val_nd["y"] for val_nd in self.nodos if val_nd["nivel"] == val_niv) * val_z + val_oy
            self.canvas.create_line(
                val_ox + 14 * val_z,
                val_y_niv,
                val_ox + val_ancho_escalado - 14 * val_z,
                val_y_niv,
                fill="#FCEEF3",
                dash=(4, 4),
            )
            self.canvas.create_text(
                val_ox + 18 * val_z,
                val_y_niv - 18 * val_z,
                text=f"Nivel {val_niv}",
                anchor="w",
                fill="#C288A3",
                font=("Segoe UI", val_tam_nivel, "bold"),
            )

        val_caja_w, val_caja_h = 72 * val_z, 46 * val_z
        val_tam_titulo = max(7, int(round(9 * val_z)))
        val_tam_sub = max(6, int(round(8 * val_z)))
        val_tam_rama = max(6, int(round(8 * val_z)))

        for val_nd in self.nodos:
            val_px, val_py = val_nd["x"] * val_z + val_ox, val_nd["y"] * val_z + val_oy
            _, val_border_padre = FIJO_PALETA_PASTEL_N.get(val_nd["n"], ("#FDE8EF", "#C96A92"))
            for val_etiqueta_rama, val_h_idx in (("n-1", val_nd["izq"]), ("n-2", val_nd["der"])):
                if val_h_idx is not None:
                    val_hijo = self.nodos[val_h_idx]
                    val_hx, val_hy = val_hijo["x"] * val_z + val_ox, val_hijo["y"] * val_z + val_oy
                    val_activa = val_hijo["estado"] != "pendiente"
                    _, val_border_hijo = FIJO_PALETA_PASTEL_N.get(val_hijo["n"], ("#FDE8EF", "#C96A92"))
                    val_color_linea = val_border_hijo if val_activa else "#E8C8D5"
                    val_grosor = max(1.0, (2.4 if val_activa else 1.4) * val_z)

                    val_y_inicio = val_py + val_caja_h / 2
                    val_y_fin = val_hy - val_caja_h / 2
                    self.canvas.create_line(val_px, val_y_inicio, val_hx, val_y_fin, fill=val_color_linea, width=val_grosor)

                    val_mx = val_px + (val_hx - val_px) * 0.42 + (-18 if val_etiqueta_rama == "n-1" else 18) * val_z
                    val_my = val_y_inicio + (val_y_fin - val_y_inicio) * 0.42
                    self.canvas.create_text(
                        val_mx,
                        val_my,
                        text=val_etiqueta_rama,
                        fill=val_border_padre if val_activa else "#B68DA1",
                        font=("Segoe UI", val_tam_rama, "bold"),
                    )

        for val_nd in self.nodos:
            val_x, val_y = val_nd["x"] * val_z + val_ox, val_nd["y"] * val_z + val_oy
            val_fill_c, val_outline_c, val_grosor = self._colores_nodo_pastel(val_nd, val_nd["id"] == val_id_enfocado)
            self._dibujar_caja_nodo(val_x, val_y, val_caja_w, val_caja_h, val_fill_c, val_outline_c, val_grosor)

            self.canvas.create_text(
                val_x,
                val_y - 9 * val_z,
                text=f"esc({val_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", val_tam_titulo, "bold"),
            )

            val_subtexto = f"= {val_nd['valor']}" if val_nd["estado"] == "resuelto" else ("base" if val_nd["n"] in (1, 2) else "?")
            val_color_sub = self.accent_dark if val_nd["estado"] == "resuelto" else self.text_muted
            self.canvas.create_text(
                val_x,
                val_y + 10 * val_z,
                text=val_subtexto,
                fill=val_color_sub,
                font=("Segoe UI", val_tam_sub, "bold"),
            )

        # Sincronizar barras de desplazamiento con el desplazamiento actual
        val_bbox = self.canvas.bbox("all")
        if val_bbox:
            val_x0, val_y0, val_x1, val_y1 = val_bbox
            val_pad_x = max(80.0, val_cw * 0.5)
            val_pad_y = max(80.0, val_ch * 0.5)
            val_rx0 = min(val_x0 - val_pad_x, 0.0)
            val_ry0 = min(val_y0 - val_pad_y, 0.0)
            val_rx1 = max(val_x1 + val_pad_x, val_cw)
            val_ry1 = max(val_y1 + val_pad_y, val_ch)
            self.canvas.configure(scrollregion=(val_rx0, val_ry0, val_rx1, val_ry1))

    def paso_siguiente(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.indice_paso += 1
            self._actualizar_vista()
        else:
            self._detener_auto()

    def paso_anterior(self):
        self._detener_auto()
        if self.indice_paso >= 0:
            self.indice_paso -= 1
            self._actualizar_vista()

    def reiniciar_pasos(self):
        self._detener_auto()
        self.indice_paso = -1
        self._actualizar_vista()

    def toggle_auto(self):
        if self.auto_job is not None:
            self._detener_auto()
        else:
            if self.indice_paso >= len(self.eventos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(650, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    val_root = tk.Tk()
    val_app = AppEscaleraFemenina(val_root)
    val_root.mainloop()
