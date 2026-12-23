import tkinter as tk
from tkinter import messagebox, ttk


FIJO_PALETA_NODOS = {
    "base": ("#E7F8F1", "#3E9E7E"),       # Menta pastel para caso base (n < 10)
    "interna": ("#F3E8FF", "#9E78C9"),    # Lavanda pastel para S(n / 10)
    "externa": ("#FFE4EC", "#D96B94"),    # Rosa pastel para S(interno + residuo)
    "raiz": ("#FFF0D9", "#D49B42"),       # Durazno pastel para llamada inicial
}


def generar_traza_s(val_n):
    """
    Genera los pasos de la prueba de escritorio y los nodos visuales para S(n):
      - Si n < 10: devuelve n
      - Si n >= 10: evalúa S(S(n / 10) + (n % 10))
    """
    val_pasos = []
    val_nodos = []
    val_contador_paso = [0]

    def recorrer(val_valor_n, nivel=0, padre_id=None, rol="raiz", origen_suma=""):
        val_contador_paso[0] += 1
        val_num_paso = val_contador_paso[0]
        val_nodo_id = len(val_nodos)

        val_llamada_str = f"S({val_valor_n})"
        if origen_suma:
            val_llamada_str += f" <- {origen_suma}"

        val_nodo = {
            "id": val_nodo_id,
            "n": val_valor_n,
            "paso_aparicion": val_num_paso,
            "nivel": nivel,
            "padre": padre_id,
            "hijos": [],  # lista de (etiqueta_rama, id_hijo)
            "rol": "base" if val_valor_n < 10 else rol,
            "resultado": None,
            "estado": "pendiente",  # pendiente | activo | resuelto
            "x": 0.0,
            "y": 0.0,
        }
        val_nodos.append(val_nodo)

        if padre_id is not None:
            val_nodos[padre_id]["hijos"].append((origen_suma if origen_suma else "n / 10", val_nodo_id))

        if val_valor_n < 10:
            val_nodo["resultado"] = val_valor_n
            val_pasos.append({
                "paso": val_num_paso,
                "nodo_id": val_nodo_id,
                "llamada": val_llamada_str,
                "menor_10": "Sí",
                "div_10": "—",
                "mod_10": "—",
                "que_hace": f"Devuelve {val_valor_n}",
                "explicacion": f"Como {val_valor_n} < 10, se cumple el caso base y S({val_valor_n}) devuelve {val_valor_n}.",
                "resultado": str(val_valor_n),
                "tipo": "base",
            })
            return val_valor_n, val_nodo_id

        val_cociente = val_valor_n // 10
        val_residuo = val_valor_n % 10
        val_que_hace = f"S(S({val_cociente}) + {val_residuo}) -> primero se resuelve lo de adentro: S({val_cociente})"

        val_pasos.append({
            "paso": val_num_paso,
            "nodo_id": val_nodo_id,
            "llamada": val_llamada_str,
            "menor_10": "No",
            "div_10": str(val_cociente),
            "mod_10": str(val_residuo),
            "que_hace": val_que_hace,
            "explicacion": (
                f"En S({val_valor_n}): {val_valor_n} / 10 = {val_cociente} y {val_valor_n} % 10 = {val_residuo}. "
                f"Primero se evalúa la llamada interna S({val_cociente})."
            ),
            "resultado": "Esperar",
            "tipo": "call",
        })

        # 1) Resolver llamada recursiva interna S(n / 10)
        val_val_interno, _ = recorrer(val_cociente, nivel + 1, val_nodo_id, rol="interna", origen_suma="")

        # 2) Resolver llamada externa S(val_interno + residuo)
        val_suma_externa = val_val_interno + val_residuo
        val_etiqueta = f"{val_val_interno} + {val_residuo}"
        val_val_final, _ = recorrer(val_suma_externa, nivel + 1, val_nodo_id, rol="externa", origen_suma=val_etiqueta)

        val_nodo["resultado"] = val_val_final
        return val_val_final, val_nodo_id

    val_resultado_total, _ = recorrer(val_n, nivel=0, padre_id=None, rol="raiz", origen_suma="")
    return val_resultado_total, val_pasos, val_nodos


def calcular_layout_ordenado(val_nodos, val_sep_h=150, val_alto_nivel=128, val_margen_x=90, val_margen_top=70):
    """
    Ordena los nodos sin encimarse: coloca hojas en orden con separación amplia
    y centra cada nodo padre entre sus hijos.
    """
    if not val_nodos:
        return 820, 460

    val_hoja_idx = [0]

    def asignar_x(val_idx):
        val_nd = val_nodos[val_idx]
        val_hijos_ids = [val_h_id for _, val_h_id in val_nd["hijos"]]

        if not val_hijos_ids:
            val_nd["x"] = val_hoja_idx[0] * val_sep_h
            val_hoja_idx[0] += 1
            return

        for val_h_id in val_hijos_ids:
            asignar_x(val_h_id)

        val_nd["x"] = sum(val_nodos[val_h_id]["x"] for val_h_id in val_hijos_ids) / len(val_hijos_ids)

    asignar_x(0)

    val_niveles = sorted(set(val_nd["nivel"] for val_nd in val_nodos))
    for val_niv in val_niveles:
        val_en_niv = sorted([val_nd for val_nd in val_nodos if val_nd["nivel"] == val_niv], key=lambda val_d: val_d["x"])
        for val_i in range(1, len(val_en_niv)):
            if val_en_niv[val_i]["x"] - val_en_niv[val_i - 1]["x"] < val_sep_h:
                val_en_niv[val_i]["x"] = val_en_niv[val_i - 1]["x"] + val_sep_h

    for val_niv in reversed(val_niveles):
        for val_nd in val_nodos:
            if val_nd["nivel"] == val_niv and val_nd["hijos"]:
                val_hijos_ids = [val_h_id for _, val_h_id in val_nd["hijos"]]
                val_nd["x"] = sum(val_nodos[val_h_id]["x"] for val_h_id in val_hijos_ids) / len(val_hijos_ids)

    for val_niv in val_niveles:
        val_en_niv = sorted([val_nd for val_nd in val_nodos if val_nd["nivel"] == val_niv], key=lambda val_d: val_d["x"])
        for val_i in range(1, len(val_en_niv)):
            if val_en_niv[val_i]["x"] - val_en_niv[val_i - 1]["x"] < val_sep_h:
                val_en_niv[val_i]["x"] = val_en_niv[val_i - 1]["x"] + val_sep_h

    val_min_x = min(val_nd["x"] for val_nd in val_nodos)
    for val_nd in val_nodos:
        val_nd["x"] = val_nd["x"] - val_min_x + val_margen_x
        val_nd["y"] = val_margen_top + val_nd["nivel"] * val_alto_nivel

    val_max_x = max(val_nd["x"] for val_nd in val_nodos)
    val_max_y = max(val_nd["y"] for val_nd in val_nodos)

    return int(val_max_x + val_margen_x + 40), int(val_max_y + 95)


class AppRecursionAnidadaS:
    def __init__(self, val_root):
        self.root = val_root
        self.root.title("✨ Recursión Anidada S(n) — Prueba de Escritorio Interactiva")
        self.root.geometry("1320x800")
        self.root.minsize(1040, 660)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#C84B7E"
        self.accent_dark = "#7D1E48"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.pasos = []
        self.nodos = []
        self.ancho_arbol = 820
        self.alto_arbol = 460
        self.indice_paso = -1
        self.auto_job = None

        # Zoom y desplazamiento con mouse
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last = None

        self._configurar_estilos()
        self._construir_ui()
        self.cargar_numero(789)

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
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background="#B97A95",
            foreground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        # Encabezado
        val_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        val_header.pack(fill="x")

        tk.Label(
            val_header,
            text="🌷 Recursión Anidada S(n) — Prueba de Escritorio Detallada",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            val_header,
            text="Resultado S(789) = —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        # Barra de controles
        val_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        val_controls.pack(fill="x")

        tk.Label(
            val_controls,
            text="Número n:",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="789")
        val_entry_n = tk.Entry(
            val_controls,
            textvariable=self.var_n,
            width=9,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
            highlightbackground="#E6B8CA",
            highlightthickness=1,
        )
        val_entry_n.pack(side="left", padx=(6, 8))
        val_entry_n.bind("<Return>", lambda _e: self.on_calcular())

        ttk.Button(val_controls, text="Calcular", style="Rosa.TButton", command=self.on_calcular).pack(side="left", padx=3)
        ttk.Button(val_controls, text="Ejemplo 789", style="Suave.TButton", command=lambda: self.cargar_numero(789)).pack(side="left", padx=3)
        ttk.Button(val_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=3)
        ttk.Button(val_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=3)
        self.btn_auto = ttk.Button(val_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=3)
        ttk.Button(val_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=3)
        self.btn_zoom = ttk.Button(val_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista)
        self.btn_zoom.pack(side="left", padx=(8, 3))

        self.lbl_paso = tk.Label(
            val_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        # Cuerpo principal dividido
        val_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        val_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        # Izquierda: Diagrama visual de llamadas anidadas
        val_left_card = tk.Frame(val_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        val_body.add(val_left_card, stretch="always", minsize=460)

        val_top_left = tk.Frame(val_left_card, bg=self.bg_card, padx=12, pady=8)
        val_top_left.pack(fill="x")

        tk.Label(
            val_top_left,
            text="🌸 Flujo Visual de Llamadas Anidadas (Arrastra · Zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        val_leyenda = tk.Frame(val_top_left, bg=self.bg_card)
        val_leyenda.pack(side="right")
        self._badge(val_leyenda, "raiz", "Inicial")
        self._badge(val_leyenda, "interna", "Interna")
        self._badge(val_leyenda, "externa", "Externa")
        self._badge(val_leyenda, "base", "Base (<10)")

        val_canvas_wrap = tk.Frame(val_left_card, bg=self.bg_card)
        val_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(val_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        val_scroll_x = ttk.Scrollbar(val_canvas_wrap, orient="horizontal", command=self._scroll_x)
        val_scroll_y = ttk.Scrollbar(val_canvas_wrap, orient="vertical", command=self._scroll_y)
        self.canvas.configure(xscrollcommand=val_scroll_x.set, yscrollcommand=val_scroll_y.set)

        val_scroll_y.pack(side="right", fill="y")
        val_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_diagrama())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda val_e: self._aplicar_zoom(1.12, val_e.x, val_e.y))
        self.canvas.bind("<Button-5>", lambda val_e: self._aplicar_zoom(1 / 1.12, val_e.x, val_e.y))
        self.canvas.bind("<ButtonPress-1>", self._drag_start)
        self.canvas.bind("<B1-Motion>", self._drag_move)
        self.canvas.bind("<ButtonRelease-1>", self._drag_end)

        self.lbl_explicacion = tk.Label(
            val_left_card,
            text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        # Derecha: Regla matemática + Tabla de prueba de escritorio
        val_right_panel = tk.Frame(val_body, bg=self.bg_main)
        val_body.add(val_right_panel, stretch="never", minsize=560)

        val_regla_card = tk.Frame(
            val_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        val_regla_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            val_regla_card,
            text="Definición recursiva anidada S(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            val_regla_card,
            text="• S(n) = n                 si n < 10\n• S(n) = S(S(n / 10) + (n % 10))   si n ≥ 10",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        val_tabla_card = tk.Frame(val_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        val_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            val_tabla_card,
            text="📋 Prueba de Escritorio (Paso a Paso)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        val_cols = ("paso", "llamada", "menor_10", "div_10", "mod_10", "que_hace", "resultado")
        self.tree = ttk.Treeview(val_tabla_card, columns=val_cols, show="headings", style="Traza.Treeview")

        val_encabezados = {
            "paso": ("Paso", 46, "center"),
            "llamada": ("Llamada", 118, "center"),
            "menor_10": ("¿n < 10?", 68, "center"),
            "div_10": ("n / 10", 60, "center"),
            "mod_10": ("n % 10", 60, "center"),
            "que_hace": ("¿Qué hace?", 255, "w"),
            "resultado": ("Resultado", 76, "center"),
        }

        for val_col, (val_texto, val_ancho, val_ancla) in val_encabezados.items():
            self.tree.heading(val_col, text=val_texto)
            self.tree.column(val_col, width=val_ancho, anchor=val_ancla)

        val_tree_scroll = ttk.Scrollbar(val_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=val_tree_scroll.set)
        val_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _badge(self, val_parent, rol, val_texto):
        fill, val_border = FIJO_PALETA_NODOS[rol]
        val_item = tk.Frame(val_parent, bg=self.bg_card)
        val_item.pack(side="left", padx=4)
        val_c = tk.Canvas(val_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        val_c.pack(side="left", padx=(0, 2))
        val_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=val_border, width=1.5)
        tk.Label(val_item, text=val_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def on_calcular(self):
        self._detener_auto()
        val_texto = self.var_n.get().strip()
        try:
            val_n = int(val_texto)
        except ValueError:
            messagebox.showwarning("Entrada inválida", "Ingresa un número entero positivo (por ejemplo, 789).")
            return

        if val_n < 0:
            messagebox.showwarning("Número negativo", "Ingresa un número entero mayor o igual a 0.")
            return

        self.cargar_numero(val_n)

    def cargar_numero(self, val_n):
        self.var_n.set(str(val_n))
        self.pan_x = 0.0
        self.pan_y = 0.0
        val_resultado_final, self.pasos, self.nodos = generar_traza_s(val_n)
        self.ancho_arbol, self.alto_arbol = calcular_layout_ordenado(self.nodos)
        self.lbl_resultado.config(text=f"Resultado S({val_n}) = {val_resultado_final}")

        for val_fila in self.tree.get_children():
            self.tree.delete(val_fila)

        for val_p in self.pasos:
            self.tree.insert(
                "",
                "end",
                iid=str(val_p["paso"]),
                values=(
                    val_p["paso"],
                    val_p["llamada"],
                    val_p["menor_10"],
                    val_p["div_10"],
                    val_p["mod_10"],
                    val_p["que_hace"],
                    val_p["resultado"],
                ),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _actualizar_vista(self):
        for val_nd in self.nodos:
            val_nd["estado"] = "pendiente"

        val_nodo_actual_id = None
        for val_i in range(self.indice_paso + 1):
            val_ev = self.pasos[val_i]
            val_nd = self.nodos[val_ev["nodo_id"]]
            val_nodo_actual_id = val_nd["id"]
            if val_ev["tipo"] == "base":
                val_nd["estado"] = "resuelto"
            elif val_nd["estado"] != "resuelto":
                val_nd["estado"] = "activo"

        val_total_pasos = len(self.pasos)
        self.lbl_paso.config(text=f"Paso {self.indice_paso + 1} / {val_total_pasos}")

        if 0 <= self.indice_paso < val_total_pasos:
            val_ev_actual = self.pasos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {val_ev_actual['paso']}: {val_ev_actual['explicacion']}")
            iid = str(val_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_diagrama(val_nodo_actual_id)

    def _dibujar_caja(self, val_x, val_y, val_w, val_h, fill, outline, width):
        val_r = max(4.0, 10.0 * self.zoom)
        val_x0, val_y0, val_x1, val_y1 = val_x - val_w / 2, val_y - val_h / 2, val_x + val_w / 2, val_y + val_h / 2
        val_pts = [
            val_x0 + val_r, val_y0, val_x1 - val_r, val_y0, val_x1, val_y0, val_x1, val_y0 + val_r,
            val_x1, val_y1 - val_r, val_x1, val_y1, val_x1 - val_r, val_y1, val_x0 + val_r, val_y1,
            val_x0, val_y1, val_x0, val_y1 - val_r, val_x0, val_y0 + val_r, val_x0, val_y0,
        ]
        self.canvas.create_polygon(val_pts, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_diagrama(self, val_id_enfocado=None):
        self.canvas.delete("all")
        if not self.nodos:
            return

        if val_id_enfocado is None and 0 <= self.indice_paso < len(self.pasos):
            val_id_enfocado = self.pasos[self.indice_paso]["nodo_id"]

        val_z = self.zoom
        val_cw = max(1.0, float(self.canvas.winfo_width()))
        val_ch = max(1.0, float(self.canvas.winfo_height()))
        val_ancho_esc = self.ancho_arbol * val_z
        val_alto_esc = self.alto_arbol * val_z

        val_base_x = max(0.0, (val_cw - val_ancho_esc) / 2.0)
        val_ox = val_base_x + self.pan_x
        val_oy = self.pan_y

        val_caja_w, val_caja_h = 92 * val_z, 48 * val_z
        val_f_titulo = max(7, int(round(9 * val_z)))
        val_f_sub = max(6, int(round(8 * val_z)))
        val_f_rama = max(6, int(round(8 * val_z)))

        # Líneas de conexión y etiquetas de rama
        for val_nd in self.nodos:
            val_px, val_py = val_nd["x"] * val_z + val_ox, val_nd["y"] * val_z + val_oy
            for val_etiqueta, val_h_id in val_nd["hijos"]:
                val_hijo = self.nodos[val_h_id]
                val_hx, val_hy = val_hijo["x"] * val_z + val_ox, val_hijo["y"] * val_z + val_oy
                val_activa = val_hijo["estado"] != "pendiente"
                _, val_b_hijo = FIJO_PALETA_NODOS.get(val_hijo["rol"], ("#FDE8EF", "#C84B7E"))
                val_color_lin = val_b_hijo if val_activa else "#E8C8D5"
                val_grosor = max(1.0, (2.4 if val_activa else 1.4) * val_z)

                val_y_ini = val_py + val_caja_h / 2
                val_y_fin = val_hy - val_caja_h / 2
                self.canvas.create_line(val_px, val_y_ini, val_hx, val_y_fin, fill=val_color_lin, width=val_grosor)

                val_mx = (val_px + val_hx) / 2.0
                val_my = (val_y_ini + val_y_fin) / 2.0
                self.canvas.create_text(
                    val_mx,
                    val_my,
                    text=val_etiqueta,
                    fill=self.accent_dark if val_activa else "#B58BA0",
                    font=("Segoe UI", val_f_rama, "bold"),
                )

        # Nodos
        for val_nd in self.nodos:
            val_x, val_y = val_nd["x"] * val_z + val_ox, val_nd["y"] * val_z + val_oy
            val_fill_c, val_outline_c = FIJO_PALETA_NODOS.get(val_nd["rol"], ("#FDE8EF", "#C84B7E"))
            if val_nd["estado"] == "pendiente":
                val_fill_c = "#FFFDFE"
            val_grosor = max(2.0, (3.5 if val_nd["id"] == val_id_enfocado else 2.0) * val_z)

            self._dibujar_caja(val_x, val_y, val_caja_w, val_caja_h, val_fill_c, val_outline_c, val_grosor)
            self.canvas.create_text(
                val_x,
                val_y - 9 * val_z,
                text=f"S({val_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", val_f_titulo, "bold"),
            )
            val_estado_txt = f"= {val_nd['resultado']}" if val_nd["estado"] != "pendiente" else f"paso {val_nd['paso_aparicion']}"
            self.canvas.create_text(
                val_x,
                val_y + 10 * val_z,
                text=val_estado_txt,
                fill=self.accent_dark if val_nd["estado"] != "pendiente" else self.text_muted,
                font=("Segoe UI", val_f_sub, "bold"),
            )

        val_bbox = self.canvas.bbox("all")
        if val_bbox:
            val_x0, val_y0, val_x1, val_y1 = val_bbox
            val_pad_x = max(80.0, val_cw * 0.5)
            val_pad_y = max(80.0, val_ch * 0.5)
            self.canvas.configure(
                scrollregion=(
                    min(val_x0 - val_pad_x, 0.0),
                    min(val_y0 - val_pad_y, 0.0),
                    max(val_x1 + val_pad_x, val_cw),
                    max(val_y1 + val_pad_y, val_ch),
                )
            )

    def _drag_start(self, val_event):
        self._drag_last = (val_event.x, val_event.y)
        self.canvas.configure(cursor="hand2")

    def _drag_move(self, val_event):
        if self._drag_last is None:
            return
        self.pan_x += val_event.x - self._drag_last[0]
        self.pan_y += val_event.y - self._drag_last[1]
        self._drag_last = (val_event.x, val_event.y)
        self._dibujar_diagrama()

    def _drag_end(self, _event):
        self._drag_last = None
        self.canvas.configure(cursor="fleur")

    def _scroll_x(self, *val_args):
        if val_args[0] == "moveto":
            val_frac = float(val_args[1])
            val_cw = max(1.0, float(self.canvas.winfo_width()))
            val_total_w = max(val_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -val_frac * max(0.0, val_total_w - val_cw)
            self._dibujar_diagrama()
        elif val_args[0] == "scroll":
            self.pan_x -= float(val_args[1]) * (90.0 if val_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _scroll_y(self, *val_args):
        if val_args[0] == "moveto":
            val_frac = float(val_args[1])
            val_ch = max(1.0, float(self.canvas.winfo_height()))
            val_total_h = max(val_ch, self.alto_arbol * self.zoom)
            self.pan_y = -val_frac * max(0.0, val_total_h - val_ch)
            self._dibujar_diagrama()
        elif val_args[0] == "scroll":
            self.pan_y -= float(val_args[1]) * (90.0 if val_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _on_mousewheel(self, val_event):
        if val_event.delta > 0:
            self._aplicar_zoom(1.12, val_event.x, val_event.y)
        elif val_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, val_event.x, val_event.y)

    def _aplicar_zoom(self, val_factor, val_cx, val_cy):
        val_nuevo = max(self.zoom_min, min(self.zoom_max, self.zoom * val_factor))
        if abs(val_nuevo - self.zoom) < 1e-4:
            return
        val_ratio = val_nuevo / self.zoom
        self.pan_x = val_cx - (val_cx - self.pan_x) * val_ratio
        self.pan_y = val_cy - (val_cy - self.pan_y) * val_ratio
        self.zoom = val_nuevo
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_diagrama()

    def resetear_vista(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_diagrama()

    def paso_siguiente(self):
        if self.indice_paso < len(self.pasos) - 1:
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
            if self.indice_paso >= len(self.pasos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(700, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    val_root = tk.Tk()
    val_app = AppRecursionAnidadaS(val_root)
    val_root.mainloop()
