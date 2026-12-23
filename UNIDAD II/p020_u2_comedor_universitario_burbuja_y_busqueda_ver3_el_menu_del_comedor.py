import tkinter as tk
from tkinter import ttk


def obtener_platos():
    val_raw = [
        (1, "Aji de gallina", 8, 45),
        (2, "Chairo", 5, 60),
        (3, "Trucha frita", 12, 25),
        (4, "Lomo saltado", 10, 50),
        (5, "Sopa de quinua", 4, 70),
        (6, "Pollo broaster", 9, 40),
        (7, "Cuy chactado", 25, 8),
        (8, "Tallarin saltado", 7, 30),
    ]
    return [
        {
            "orden": val_o,
            "nombre": val_n,
            "precio": val_p,
            "unidades": val_u,
            "ingreso": val_p * val_u,
        }
        for val_o, val_n, val_p, val_u in val_raw
    ]


def antes_en_ranking(val_a, val_b):
    if val_a["ingreso"] != val_b["ingreso"]:
        return val_a["ingreso"] > val_b["ingreso"]
    return val_a["unidades"] > val_b["unidades"]


def burbuja_bandera(val_lista_original):
    val_arr = [dict(val_x) for val_x in val_lista_original]
    val_n = len(val_arr)
    val_comps = 0
    val_inters = 0
    val_pasadas = 0

    for val_i in range(val_n - 1):
        val_pasadas += 1
        val_cambio = False
        for val_j in range(val_n - 1 - val_i):
            val_comps += 1
            if not antes_en_ranking(val_arr[val_j], val_arr[val_j + 1]):
                val_arr[val_j], val_arr[val_j + 1] = val_arr[val_j + 1], val_arr[val_j]
                val_inters += 1
                val_cambio = True
        if not val_cambio:
            break

    return {
        "ordenado": val_arr,
        "comparaciones": val_comps,
        "intercambios": val_inters,
        "pasadas": val_pasadas,
    }


def buscar_nombre_secuencial(val_ranking, val_nombre):
    val_objetivo = val_nombre.strip().lower()
    for val_idx, val_plato in enumerate(val_ranking):
        if val_plato["nombre"].lower() == val_objetivo:
            return val_idx + 1, val_plato
    return -1, None


def buscar_primer_menor_250(val_ranking):
    for val_idx, val_plato in enumerate(val_ranking):
        if val_plato["ingreso"] < 250:
            return val_idx + 1, val_plato
    return -1, None


def resumen_general(val_platos):
    val_total_ing = sum(val_p["ingreso"] for val_p in val_platos)
    val_prom_ing = val_total_ing / len(val_platos)
    val_sobre_prom = sum(1 for val_p in val_platos if val_p["ingreso"] > val_prom_ing)
    val_total_uni = sum(val_p["unidades"] for val_p in val_platos)
    val_mas_vendido = max(val_platos, key=lambda val_p: val_p["unidades"])
    return {
        "total_ingreso": val_total_ing,
        "promedio": val_prom_ing,
        "sobre_promedio": val_sobre_prom,
        "total_unidades": val_total_uni,
        "mas_vendido": val_mas_vendido,
    }


class VentanaComedorFemenina:
    def __init__(self, val_root):
        self.root = val_root
        self.root.title("El Menu del Comedor Universitario")
        self.root.geometry("1120x740")
        self.root.minsize(960, 650)

        self.bg_main = "#FFF8FA"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDECEF"
        self.border_col = "#F7CFD8"
        self.text_dark = "#4A2C3A"
        self.text_muted = "#8D6A79"
        self.accent_rose = "#E76F9A"
        self.accent_rose_hover = "#D45684"
        self.accent_plum = "#9D6B9F"
        self.accent_peach = "#F4978E"

        self.root.configure(bg=self.bg_main)

        self.platos = obtener_platos()
        self.res_orig = burbuja_bandera(self.platos)
        self.ranking = self.res_orig["ordenado"]
        self.stats = resumen_general(self.platos)

        self.escenarios = {
            "Original": self.res_orig,
            "Ya ordenado": burbuja_bandera(self.ranking),
            "Invertido": burbuja_bandera(list(reversed(self.ranking))),
        }

        self.secciones = {}
        self.botones_nav = {}

        self._configurar_estilos()
        self._construir_interfaz()
        self._mostrar_seccion("ranking")

    def _configurar_estilos(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Rosa.Treeview",
            background=self.bg_card,
            foreground=self.text_dark,
            fieldbackground=self.bg_card,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Rosa.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.text_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Rosa.Treeview",
            background=[("selected", "#FAD2DC")],
            foreground=[("selected", self.text_dark)],
        )

    def _crear_boton_estilizado(self, val_parent, val_texto, val_comando, bg=None, fg="#FFFFFF", padx=14, pady=7, font_size=9):
        val_color_base = bg if bg else self.accent_rose
        return tk.Button(
            val_parent,
            text=val_texto,
            command=val_comando,
            bg=val_color_base,
            fg=fg,
            activebackground=self.accent_rose_hover,
            activeforeground="#FFFFFF",
            font=("Segoe UI", font_size, "bold"),
            relief="flat",
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def _construir_interfaz(self):
        val_header = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=14)
        val_header.pack(fill="x")

        tk.Label(
            val_header,
            text="El Menu del Comedor Universitario",
            font=("Segoe UI", 18, "bold"),
            fg=self.text_dark,
            bg=self.bg_main,
        ).pack(anchor="w")

        tk.Label(
            val_header,
            text="Ranking con burbuja y bandera (ingreso descendente y desempate por unidades) - Busqueda secuencial",
            font=("Segoe UI", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(anchor="w", pady=(2, 0))

        self._construir_kpis()
        self._construir_barra_botones_nav()

        self.area_contenido = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=8)
        self.area_contenido.pack(fill="both", expand=True)

        self.secciones["ranking"] = self._crear_seccion_ranking(self.area_contenido)
        self.secciones["busqueda"] = self._crear_seccion_busqueda(self.area_contenido)
        self.secciones["escenarios"] = self._crear_seccion_escenarios(self.area_contenido)
        self.secciones["interpretacion"] = self._crear_seccion_interpretacion(self.area_contenido)

    def _construir_kpis(self):
        val_kpis = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=4)
        val_kpis.pack(fill="x")

        val_items = [
            ("INGRESO TOTAL", f"S/ {self.stats['total_ingreso']}", "#D84A7E"),
            ("PROMEDIO", f"S/ {self.stats['promedio']:.2f}", "#8E5B94"),
            ("SOBRE PROMEDIO", f"{self.stats['sobre_promedio']} platos", "#C8647B"),
            ("UNIDADES TOTALES", f"{self.stats['total_unidades']} u.", "#D97757"),
            ("MAS VENDIDO", f"{self.stats['mas_vendido']['nombre']} ({self.stats['mas_vendido']['unidades']})", "#B5527C"),
        ]

        for val_idx, (val_titulo, val_valor, val_col) in enumerate(val_items):
            val_card = tk.Frame(
                val_kpis,
                bg=self.bg_card,
                padx=14,
                pady=10,
                highlightbackground=self.border_col,
                highlightthickness=1,
            )
            val_card.grid(row=0, column=val_idx, padx=(0, 10 if val_idx < len(val_items) - 1 else 0), sticky="nsew")
            val_kpis.columnconfigure(val_idx, weight=1)

            tk.Label(val_card, text=val_titulo, font=("Segoe UI", 8, "bold"), fg=self.text_muted, bg=self.bg_card).pack(anchor="w")
            tk.Label(val_card, text=val_valor, font=("Segoe UI", 11, "bold"), fg=val_col, bg=self.bg_card).pack(anchor="w", pady=(3, 0))

    def _construir_barra_botones_nav(self):
        val_barra = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=6)
        val_barra.pack(fill="x", pady=(6, 2))

        val_menu_items = [
            ("ranking", "1-3. Ranking y Barras"),
            ("busqueda", "4. Busqueda Secuencial"),
            ("escenarios", "5. Escenarios y Metricas"),
            ("interpretacion", "6. Interpretacion"),
        ]

        for val_clave, val_etiqueta in val_menu_items:
            val_btn = self._crear_boton_estilizado(
                val_barra,
                val_etiqueta,
                lambda val_k=val_clave: self._mostrar_seccion(val_k),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=16,
                pady=8,
                font_size=10,
            )
            val_btn.pack(side="left", padx=(0, 8))
            self.botones_nav[val_clave] = val_btn

    def _mostrar_seccion(self, val_clave_activa):
        for val_clave, val_frame in self.secciones.items():
            val_frame.pack_forget()
            val_btn = self.botones_nav[val_clave]
            if val_clave == val_clave_activa:
                val_btn.config(bg=self.accent_rose, fg="#FFFFFF")
            else:
                val_btn.config(bg=self.bg_soft, fg=self.text_dark)
        self.secciones[val_clave_activa].pack(fill="both", expand=True)

    def _crear_seccion_ranking(self, val_parent):
        val_frame = tk.Frame(val_parent, bg=self.bg_main)

        val_izq = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        val_der = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_der.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            val_izq,
            text="Ranking Ordenado de Platos",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        val_cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        val_tree = ttk.Treeview(val_izq, columns=val_cols, show="headings", height=9, style="Rosa.Treeview")
        for val_c, val_txt, val_w in [
            ("puesto", "#", 45),
            ("plato", "Plato", 155),
            ("precio", "Precio", 65),
            ("unidades", "Unid.", 65),
            ("ingreso", "Ingreso", 80),
        ]:
            val_tree.heading(val_c, text=val_txt)
            val_tree.column(val_c, width=val_w, anchor="center" if val_c != "plato" else "w")

        for val_idx, val_p in enumerate(self.ranking):
            val_tree.insert(
                "",
                "end",
                values=(val_idx + 1, val_p["nombre"], f"S/ {val_p['precio']}", val_p["unidades"], f"S/ {val_p['ingreso']}"),
            )
        val_tree.pack(fill="both", expand=True)

        tk.Label(
            val_der,
            text="Barras de Ingreso por Plato (S/)",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        tk.Label(
            val_der,
            text=f"Linea punteada: Promedio semanal (S/ {self.stats['promedio']:.2f})",
            font=("Segoe UI", 9),
            fg=self.text_muted,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        val_canvas = tk.Canvas(val_der, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        val_canvas.pack(fill="both", expand=True)

        val_paleta = ["#F48FB1", "#CE93D8", "#F48FB1", "#FFAB91", "#F48FB1", "#CE93D8", "#FFAB91", "#F48FB1"]
        val_max_ing = max(val_p["ingreso"] for val_p in self.ranking)
        val_prom = self.stats["promedio"]

        def dibujar_barras(val_event=None):
            val_canvas.delete("all")
            val_w = val_canvas.winfo_width()
            val_h = val_canvas.winfo_height()
            if val_w < 120 or val_h < 120:
                return

            val_izq_m = 130
            val_der_m = 62
            val_sup_m = 14
            val_inf_m = 26
            val_area_w = max(40, val_w - val_izq_m - val_der_m)
            val_area_h = max(40, val_h - val_sup_m - val_inf_m)
            val_paso = val_area_h / len(self.ranking)
            val_alto_b = max(12, val_paso * 0.62)

            for val_i, val_p in enumerate(self.ranking):
                val_yc = val_sup_m + val_paso * val_i + val_paso / 2
                val_largo = (val_p["ingreso"] / val_max_ing) * val_area_w
                val_canvas.create_text(
                    val_izq_m - 8,
                    val_yc,
                    text=f"{val_i + 1}. {val_p['nombre']}",
                    anchor="e",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold" if val_p["ingreso"] > val_prom else "normal"),
                )
                val_canvas.create_rectangle(val_izq_m, val_yc - val_alto_b / 2, val_izq_m + val_area_w, val_yc + val_alto_b / 2, fill="#FCE4EC", outline="")
                val_canvas.create_rectangle(val_izq_m, val_yc - val_alto_b / 2, val_izq_m + val_largo, val_yc + val_alto_b / 2, fill=val_paleta[val_i % len(val_paleta)], outline="")
                val_canvas.create_text(
                    val_izq_m + val_largo + 7,
                    val_yc,
                    text=f"S/ {val_p['ingreso']}",
                    anchor="w",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold"),
                )

            val_x_prom = val_izq_m + (val_prom / val_max_ing) * val_area_w
            val_canvas.create_line(val_x_prom, val_sup_m - 4, val_x_prom, val_h - val_inf_m + 4, fill=self.accent_plum, dash=(5, 3), width=2)
            val_canvas.create_text(
                val_x_prom,
                val_h - val_inf_m + 14,
                text=f"Prom S/ {val_prom:.1f}",
                fill=self.accent_plum,
                font=("Segoe UI", 8, "bold"),
            )

        val_canvas.bind("<Configure>", dibujar_barras)
        return val_frame

    def _crear_seccion_busqueda(self, val_parent):
        val_frame = tk.Frame(val_parent, bg=self.bg_main)

        val_card1 = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_card1.pack(fill="x", pady=(0, 12))

        tk.Label(
            val_card1,
            text="4(a). Busqueda secuencial por nombre en el ranking",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        val_fila = tk.Frame(val_card1, bg=self.bg_card)
        val_fila.pack(fill="x", pady=10)

        val_entrada = tk.Entry(
            val_fila,
            font=("Segoe UI", 10),
            bg="#FFFBFD",
            fg=self.text_dark,
            insertbackground=self.accent_rose,
            highlightbackground=self.border_col,
            highlightthickness=1,
            relief="flat",
            width=28,
        )
        val_entrada.insert(0, "Trucha frita")
        val_entrada.pack(side="left", padx=(0, 10), ipady=5)

        val_res_lbl = tk.Label(val_card1, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        val_res_lbl.pack(anchor="w")

        def ejecutar_busqueda(val_texto=None):
            val_nombre = val_texto if val_texto is not None else val_entrada.get()
            val_entrada.delete(0, "end")
            val_entrada.insert(0, val_nombre)
            val_puesto, val_plato = buscar_nombre_secuencial(self.ranking, val_nombre)
            if val_plato:
                val_res_lbl.config(
                    text=f"Encontrado: '{val_plato['nombre']}' esta en el puesto #{val_puesto} (Ingreso: S/ {val_plato['ingreso']}, {val_plato['unidades']} u.)",
                    fg="#B83B6F",
                )
            else:
                val_res_lbl.config(
                    text=f"'{val_nombre.strip()}' no figura en el ranking (resultado: -1).",
                    fg=self.accent_plum,
                )

        self._crear_boton_estilizado(val_fila, "Buscar", lambda: ejecutar_busqueda(), bg=self.accent_rose).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(val_fila, "Existe: Trucha frita", lambda: ejecutar_busqueda("Trucha frita"), bg=self.accent_plum).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(val_fila, "No existe: Arroz con pollo", lambda: ejecutar_busqueda("Arroz con pollo"), bg=self.accent_peach).pack(side="left")

        ejecutar_busqueda("Trucha frita")

        val_card2 = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_card2.pack(fill="x")

        tk.Label(
            val_card2,
            text="4(b). Primer plato del ranking con ingreso menor a S/ 250",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        val_p_250, val_pl_250 = buscar_primer_menor_250(self.ranking)
        if val_pl_250:
            val_txt_250 = f"Puesto #{val_p_250}: {val_pl_250['nombre']} con ingreso S/ {val_pl_250['ingreso']} ({val_pl_250['unidades']} unidades)"
        else:
            val_txt_250 = "Ningun plato tiene ingreso menor a S/ 250."

        tk.Label(val_card2, text=val_txt_250, font=("Segoe UI", 10, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(8, 0))

        return val_frame

    def _crear_seccion_escenarios(self, val_parent):
        val_frame = tk.Frame(val_parent, bg=self.bg_main)

        val_panel_btns = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=18,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_panel_btns.pack(fill="x", pady=(0, 10))

        tk.Label(
            val_panel_btns,
            text="5. Elige un escenario para ver el trabajo de Burbuja con Bandera",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        val_fila_btns = tk.Frame(val_panel_btns, bg=self.bg_card)
        val_fila_btns.pack(anchor="w")

        val_lbl_metricas = tk.Label(val_panel_btns, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        val_lbl_metricas.pack(anchor="w", pady=(10, 0))

        val_cuerpo = tk.Frame(val_frame, bg=self.bg_main)
        val_cuerpo.pack(fill="both", expand=True)

        val_caja_barras = tk.Frame(
            val_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_caja_barras.pack(side="left", fill="both", expand=True, padx=(0, 8))

        val_caja_lista = tk.Frame(
            val_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_caja_lista.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(val_caja_barras, text="Barras de Pasadas, Comparaciones e Intercambios", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        val_canvas_m = tk.Canvas(val_caja_barras, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        val_canvas_m.pack(fill="both", expand=True)

        tk.Label(val_caja_lista, text="Orden Resultante del Escenario", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        val_listbox = tk.Listbox(
            val_caja_lista,
            bg="#FFFBFD",
            fg=self.text_dark,
            selectbackground="#FAD2DC",
            selectforeground=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        val_listbox.pack(fill="both", expand=True)

        val_botones_esc = {}

        def dibujar_metricas(val_event=None):
            val_canvas_m.delete("all")
            val_w = val_canvas_m.winfo_width()
            val_h = val_canvas_m.winfo_height()
            if val_w < 120 or val_h < 120:
                return

            val_m_izq, val_m_der, val_m_sup, val_m_inf = 135, 50, 14, 18
            val_aw = max(40, val_w - val_m_izq - val_m_der)
            val_ah = max(40, val_h - val_m_sup - val_m_inf)

            val_filas = []
            for val_nom, val_d in self.escenarios.items():
                val_filas.append((f"{val_nom} - Pasadas", val_d["pasadas"], "#F48FB1"))
                val_filas.append((f"{val_nom} - Comps", val_d["comparaciones"], "#CE93D8"))
                val_filas.append((f"{val_nom} - Interc", val_d["intercambios"], "#FFAB91"))

            val_max_v = max(val_v for _, val_v, _ in val_filas) or 1
            val_paso = val_ah / len(val_filas)
            val_alto = max(10, val_paso * 0.62)

            for val_i, (val_etq, val_val, val_col) in enumerate(val_filas):
                val_yc = val_m_sup + val_paso * val_i + val_paso / 2
                val_largo = (val_val / val_max_v) * val_aw
                val_canvas_m.create_text(val_m_izq - 8, val_yc, text=val_etq, anchor="e", fill=self.text_dark, font=("Segoe UI", 8, "bold"))
                val_canvas_m.create_rectangle(val_m_izq, val_yc - val_alto / 2, val_m_izq + val_aw, val_yc + val_alto / 2, fill="#FCE4EC", outline="")
                val_canvas_m.create_rectangle(val_m_izq, val_yc - val_alto / 2, val_m_izq + val_largo, val_yc + val_alto / 2, fill=val_col, outline="")
                val_canvas_m.create_text(val_m_izq + val_largo + 6, val_yc, text=str(val_val), anchor="w", fill=self.text_dark, font=("Segoe UI", 8, "bold"))

        def seleccionar_escenario(val_nombre_esc):
            for val_k, val_b in val_botones_esc.items():
                if val_k == val_nombre_esc:
                    val_b.config(bg=self.accent_rose, fg="#FFFFFF")
                else:
                    val_b.config(bg=self.bg_soft, fg=self.text_dark)

            val_d = self.escenarios[val_nombre_esc]
            val_lbl_metricas.config(
                text=f"{val_nombre_esc}  ->  Pasadas: {val_d['pasadas']}   |   Comparaciones: {val_d['comparaciones']}   |   Intercambios: {val_d['intercambios']}"
            )
            val_listbox.delete(0, "end")
            for val_idx, val_p in enumerate(val_d["ordenado"]):
                val_listbox.insert("end", f"  #{val_idx + 1}   {val_p['nombre']}   -   S/ {val_p['ingreso']}   ({val_p['unidades']} u.)")
            dibujar_metricas()

        for val_nombre_esc in self.escenarios:
            val_b = self._crear_boton_estilizado(
                val_fila_btns,
                val_nombre_esc,
                lambda val_n=val_nombre_esc: seleccionar_escenario(val_n),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=14,
                pady=6,
            )
            val_b.pack(side="left", padx=(0, 8))
            val_botones_esc[val_nombre_esc] = val_b

        val_canvas_m.bind("<Configure>", dibujar_metricas)
        seleccionar_escenario("Original")

        return val_frame

    def _crear_seccion_interpretacion(self, val_parent):
        val_frame = tk.Frame(val_parent, bg=self.bg_main)

        val_card = tk.Frame(
            val_frame,
            bg=self.bg_card,
            padx=22,
            pady=20,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        val_card.pack(fill="both", expand=True)

        tk.Label(
            val_card,
            text="6. Interpretacion de Resultados",
            font=("Segoe UI", 13, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 12))

        val_puntos = [
            (
                "Rentabilidad vs. unidades vendidas:",
                "Sopa de quinua es el plato mas vendido (70 unidades), pero genera S/ 280. En cambio, Lomo saltado lidera en ingresos con S/ 500 (50 unidades), confirmando que vender mas unidades no siempre deja mas dinero.",
            ),
            (
                "Desempate en el ranking:",
                "En empates de ingreso (Aji de gallina y Pollo broaster con S/ 360; Chairo y Trucha frita con S/ 300), se ubica primero el plato con mayor cantidad de unidades vendidas.",
            ),
            (
                "Promedio y primer plato bajo S/ 250:",
                f"El ingreso total es S/ {self.stats['total_ingreso']} y el promedio por plato es S/ {self.stats['promedio']:.2f} ({self.stats['sobre_promedio']} platos lo superan). El primer plato del ranking con ingreso menor a S/ 250 es Tallarin saltado (S/ 210).",
            ),
            (
                "Trabajo del algoritmo con bandera:",
                "Si la lista ya viene ordenada, la bandera detiene el algoritmo en 1 sola pasada sin intercambios; si viene invertida, realiza el maximo de pasadas, comparaciones e intercambios.",
            ),
        ]

        for val_titulo, val_desc in val_puntos:
            tk.Label(val_card, text=f"- {val_titulo}", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card).pack(anchor="w", pady=(6, 2))
            tk.Label(val_card, text=val_desc, font=("Segoe UI", 10), fg=self.text_dark, bg=self.bg_card, wraplength=980, justify="left").pack(anchor="w", padx=(14, 4))

        return val_frame


if __name__ == "__main__":
    val_root = tk.Tk()
    val_app = VentanaComedorFemenina(val_root)
    val_root.mainloop()
