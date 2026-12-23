import tkinter as tk
from tkinter import ttk, messagebox

# ---------- Colores ----------
FIJO_COLOR_NORMAL = "#B0BEC5"     # gris: fuera del subgrupo actual
FIJO_COLOR_GRUPO = "#64B5F6"      # azul: elementos del subgrupo (separados por gap)
FIJO_COLOR_TOMAR = "#FFD54F"      # amarillo: elemento i que se toma (temp)
FIJO_COLOR_COMPARA = "#EF5350"    # rojo: elemento arr[j-gap] que se compara
FIJO_COLOR_HUECO = "#FFA726"      # naranja: posición j (hueco)
FIJO_COLOR_DESPLAZA = "#AB47BC"   # morado: elemento desplazado
FIJO_COLOR_INSERTA = "#66BB6A"    # verde: temp insertado / ordenado


# ---------- Lógica: genera todos los pasos del algoritmo ----------
def generar_pasos(val_datos):
    val_arr = val_datos[:]
    val_n = len(val_arr)
    val_pasos = []

    def agregar(val_msg, val_kind="info", gap=None, val_i=None, val_j=None, val_temp=None, val_comp=()):
        val_pasos.append({
            "arr": val_arr[:], "msg": val_msg, "kind": val_kind,
            "gap": gap, "i": val_i, "j": val_j, "temp": val_temp, "comp": val_comp,
        })

    agregar("Arreglo original: " + " ".join(map(str, val_arr)))

    gap = val_n // 2
    while gap > 0:
        agregar(f"=== Nuevo incremento: gap = {gap} ===", gap=gap)

        for val_i in range(gap, val_n):
            val_temp = val_arr[val_i]
            val_j = val_i
            agregar(f"i = {val_i}: se guarda temp = arr[{val_i}] = {val_temp}",
                    "tomar", gap, val_i, val_j, val_temp)

            while val_j >= gap:
                agregar(f"Comparar arr[{val_j - gap}] = {val_arr[val_j - gap]} con temp = {val_temp}",
                        "comparar", gap, val_i, val_j, val_temp, (val_j - gap, val_j))
                if val_arr[val_j - gap] > val_temp:
                    val_valor = val_arr[val_j - gap]
                    val_arr[val_j] = val_valor
                    agregar(f"{val_valor} > {val_temp}: se desplaza {val_valor} de la posición "
                            f"{val_j - gap} a la {val_j}",
                            "desplazar", gap, val_i, val_j, val_temp, (val_j - gap, val_j))
                    val_j -= gap
                else:
                    agregar(f"{val_arr[val_j - gap]} no es mayor que {val_temp}: se detiene",
                            "detener", gap, val_i, val_j, val_temp, (val_j - gap, val_j))
                    break

            val_arr[val_j] = val_temp
            agregar(f"Se inserta temp = {val_temp} en la posición {val_j}",
                    "insertar", gap, val_i, val_j, val_temp, (val_j,))

        gap //= 2

    agregar("¡Arreglo ordenado! " + " ".join(map(str, val_arr)), "fin")
    return val_pasos


# ---------- Interfaz ----------
class AppShell:
    ANCHO, ALTO = 800, 380

    def __init__(self, val_root):
        self.root = val_root
        val_root.title("Ordenación Shell - paso a paso")
        val_root.resizable(False, False)

        self.pasos = []
        self.indice = 0
        self.auto = False
        self.after_id = None

        # Entrada de datos
        val_top = ttk.Frame(val_root, padding=8)
        val_top.pack(fill="x")
        ttk.Label(val_top, text="Datos (separados por espacio):").pack(side="left")
        self.entrada = ttk.Entry(val_top, width=30)
        self.entrada.insert(0, "64 25 12 22 11")
        self.entrada.pack(side="left", padx=6)
        ttk.Button(val_top, text="Cargar", command=self.cargar).pack(side="left")

        # Canvas
        self.canvas = tk.Canvas(val_root, width=self.ANCHO, height=self.ALTO,
                                bg="white", highlightthickness=1,
                                highlightbackground="#999")
        self.canvas.pack(padx=8)

        # Información del paso
        self.lbl_info = ttk.Label(val_root, text="", font=("Segoe UI", 11, "bold"),
                                  wraplength=780)
        self.lbl_info.pack(pady=(6, 0))
        self.lbl_vars = ttk.Label(val_root, text="", font=("Consolas", 10))
        self.lbl_vars.pack()
        self.lbl_paso = ttk.Label(val_root, text="")
        self.lbl_paso.pack()

        # Botones
        val_bar = ttk.Frame(val_root, padding=6)
        val_bar.pack()
        ttk.Button(val_bar, text="⏮ Reiniciar", command=self.reiniciar).grid(row=0, column=0, padx=3)
        ttk.Button(val_bar, text="◀ Anterior", command=self.anterior).grid(row=0, column=1, padx=3)
        ttk.Button(val_bar, text="Siguiente ▶", command=self.siguiente).grid(row=0, column=2, padx=3)
        self.btn_auto = ttk.Button(val_bar, text="▶ Reproducir", command=self.alternar_auto)
        self.btn_auto.grid(row=0, column=3, padx=3)
        ttk.Label(val_bar, text="Velocidad:").grid(row=0, column=4, padx=(12, 2))
        self.velocidad = tk.Scale(val_bar, from_=200, to=2000, orient="horizontal",
                                  length=120, showvalue=False)
        self.velocidad.set(900)
        self.velocidad.grid(row=0, column=5)
        ttk.Label(val_bar, text="(ms)").grid(row=0, column=6)

        # Registro de pasos
        val_frame_log = ttk.Frame(val_root, padding=(8, 0, 8, 8))
        val_frame_log.pack(fill="both")
        self.log = tk.Listbox(val_frame_log, height=6, font=("Consolas", 9))
        val_sb = ttk.Scrollbar(val_frame_log, command=self.log.yview)
        self.log.config(yscrollcommand=val_sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        val_sb.pack(side="right", fill="y")

        # Leyenda
        val_leyenda = ttk.Frame(val_root, padding=(8, 0, 8, 8))
        val_leyenda.pack()
        for val_color, val_txt in [(FIJO_COLOR_GRUPO, "Subgrupo"), (FIJO_COLOR_TOMAR, "temp (i)"),
                           (FIJO_COLOR_COMPARA, "Comparado"), (FIJO_COLOR_HUECO, "Posición j"),
                           (FIJO_COLOR_DESPLAZA, "Desplazado"), (FIJO_COLOR_INSERTA, "Insertado")]:
            tk.Label(val_leyenda, bg=val_color, width=2).pack(side="left", padx=(6, 2))
            ttk.Label(val_leyenda, text=val_txt).pack(side="left")

        self.cargar()

    # ----- Control -----
    def cargar(self):
        try:
            val_datos = [int(val_x) for val_x in self.entrada.get().split()]
            if len(val_datos) < 2:
                raise ValueError
            if any(val_d < 0 for val_d in val_datos):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa al menos 2 números enteros "
                                          "positivos separados por espacios.")
            return
        self.detener_auto()
        self.pasos = generar_pasos(val_datos)
        self.indice = 0
        self.log.delete(0, "end")
        self.mostrar()

    def reiniciar(self):
        self.detener_auto()
        self.indice = 0
        self.mostrar()

    def siguiente(self):
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
        else:
            self.detener_auto()

    def anterior(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar()

    def alternar_auto(self):
        if self.auto:
            self.detener_auto()
        else:
            if self.indice >= len(self.pasos) - 1:
                self.indice = 0
            self.auto = True
            self.btn_auto.config(text="⏸ Pausar")
            self.ciclo_auto()

    def ciclo_auto(self):
        if not self.auto:
            return
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
            self.after_id = self.root.after(self.velocidad.get(), self.ciclo_auto)
        else:
            self.detener_auto()

    def detener_auto(self):
        self.auto = False
        self.btn_auto.config(text="▶ Reproducir")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    # ----- Dibujo -----
    def mostrar(self):
        val_p = self.pasos[self.indice]
        self.dibujar(val_p)

        self.lbl_info.config(text=val_p["msg"])
        gap = val_p["gap"] if val_p["gap"] is not None else "-"
        val_i = val_p["i"] if val_p["i"] is not None else "-"
        val_j = val_p["j"] if val_p["j"] is not None else "-"
        val_temp = val_p["temp"] if val_p["temp"] is not None else "-"
        self.lbl_vars.config(text=f"gap = {gap}   i = {val_i}   j = {val_j}   temp = {val_temp}")
        self.lbl_paso.config(text=f"Paso {self.indice} de {len(self.pasos) - 1}")

        # Registro acumulado hasta el paso actual
        self.log.delete(0, "end")
        for val_k in range(self.indice + 1):
            self.log.insert("end", f"{val_k:>3}. {self.pasos[val_k]['msg']}")
        self.log.see("end")

    def color_barra(self, val_idx, val_p):
        val_kind, gap, val_i, val_j, val_comp = val_p["kind"], val_p["gap"], val_p["i"], val_p["j"], val_p["comp"]

        if val_kind == "fin":
            return FIJO_COLOR_INSERTA
        if gap is None:
            return FIJO_COLOR_NORMAL

        val_color = FIJO_COLOR_NORMAL
        # Subgrupo del incremento actual (mismo residuo que i)
        if val_i is not None and val_idx % gap == val_i % gap:
            val_color = FIJO_COLOR_GRUPO

        if val_kind == "tomar" and val_idx == val_i:
            val_color = FIJO_COLOR_TOMAR
        elif val_kind == "comparar":
            if val_idx == val_comp[0]:
                val_color = FIJO_COLOR_COMPARA
            elif val_idx == val_comp[1]:
                val_color = FIJO_COLOR_HUECO
        elif val_kind == "desplazar":
            if val_idx == val_comp[1]:
                val_color = FIJO_COLOR_DESPLAZA
            elif val_idx == val_comp[0]:
                val_color = FIJO_COLOR_HUECO
        elif val_kind == "detener":
            if val_idx == val_comp[0]:
                val_color = FIJO_COLOR_COMPARA
            elif val_idx == val_comp[1]:
                val_color = FIJO_COLOR_HUECO
        elif val_kind == "insertar" and val_idx == val_comp[0]:
            val_color = FIJO_COLOR_INSERTA
        return val_color

    def dibujar(self, val_p):
        val_c = self.canvas
        val_c.delete("all")
        val_arr = val_p["arr"]
        val_n = len(val_arr)
        val_maximo = max(max(val_arr), 1)

        val_margen_izq, val_margen_der = 30, 150       # espacio a la derecha para temp
        val_base_y = self.ALTO - 40
        val_alto_max = self.ALTO - 110
        val_area = self.ANCHO - val_margen_izq - val_margen_der
        val_ancho_slot = val_area / val_n
        val_ancho_barra = min(val_ancho_slot * 0.7, 90)

        # Línea base
        val_c.create_line(val_margen_izq - 10, val_base_y, val_margen_izq + val_area, val_base_y, fill="#555")

        for val_idx, val_val in enumerate(val_arr):
            val_x_centro = val_margen_izq + val_ancho_slot * val_idx + val_ancho_slot / 2
            val_x1, val_x2 = val_x_centro - val_ancho_barra / 2, val_x_centro + val_ancho_barra / 2
            val_h = max(10, (val_val / val_maximo) * val_alto_max)
            val_y1 = val_base_y - val_h
            val_c.create_rectangle(val_x1, val_y1, val_x2, val_base_y,
                               fill=self.color_barra(val_idx, val_p), outline="#37474F", width=2)
            val_c.create_text(val_x_centro, val_y1 - 12, text=str(val_val), font=("Segoe UI", 12, "bold"))
            val_c.create_text(val_x_centro, val_base_y + 16, text=f"[{val_idx}]", font=("Consolas", 10))

        # Flechas / marcas de i y j
        if val_p["i"] is not None and val_p["kind"] != "fin":
            self.marca(val_p["i"], "i", "#F9A825", val_margen_izq, val_ancho_slot, val_base_y + 32)
        if val_p["j"] is not None and val_p["kind"] in ("comparar", "desplazar", "detener", "insertar"):
            val_pos = val_p["comp"][0] if val_p["kind"] == "insertar" else val_p["j"]
            self.marca(val_pos, "j", "#EF6C00", val_margen_izq, val_ancho_slot, val_base_y + 32, desplazar=14)

        # Recuadro de temp
        if val_p["temp"] is not None and val_p["kind"] != "fin":
            val_tx = val_margen_izq + val_area + 40
            val_ht = max(10, (val_p["temp"] / val_maximo) * val_alto_max)
            val_c.create_text(val_tx + 35, 25, text="temp", font=("Segoe UI", 11, "bold"))
            val_c.create_rectangle(val_tx, val_base_y - val_ht, val_tx + 70, val_base_y,
                               fill=FIJO_COLOR_TOMAR, outline="#37474F", width=2, dash=(4, 2))
            val_c.create_text(val_tx + 35, val_base_y - val_ht - 12, text=str(val_p["temp"]),
                          font=("Segoe UI", 12, "bold"))

        # Título del gap
        if val_p["gap"] is not None:
            val_c.create_text(10, 12, anchor="w", text=f"Incremento (gap) = {val_p['gap']}",
                          font=("Segoe UI", 12, "bold"), fill="#1565C0")

    def marca(self, val_idx, val_texto, val_color, val_margen_izq, val_ancho_slot, val_y, desplazar=0):
        val_x = val_margen_izq + val_ancho_slot * val_idx + val_ancho_slot / 2 + desplazar
        self.canvas.create_text(val_x, val_y, text=f"▲{val_texto}", fill=val_color,
                                font=("Segoe UI", 10, "bold"))


if __name__ == "__main__":
    val_root = tk.Tk()
    AppShell(val_root)
    val_root.mainloop()
