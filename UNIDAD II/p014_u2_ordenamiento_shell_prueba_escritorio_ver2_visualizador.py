import tkinter as tk
from tkinter import font

class VisualizadorShell(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ordenamiento por Insercion con Incremento Shell")
        self.geometry("780x660")
        self.configure(bg="#FDFBF7")

        self.array_original = [64, 25, 12, 22, 11]
        self.reiniciar_estado()
        self.crear_interfaz()

    def reiniciar_estado(self):
        self.numeros = list(self.array_original)
        self.n = len(self.numeros)
        self.gap = self.n // 2
        self.pasada = 1
        self.i = self.gap
        self.temp = self.numeros[self.i] if self.i < self.n else 0
        self.j = self.i
        self.fase = "INICIO_PASADA"
        self.activo_idx1 = -1
        self.activo_idx2 = -1

    def crear_interfaz(self):
        val_fuente_titulo = font.Font(family="Helvetica", size=13, weight="bold")
        val_fuente_texto = font.Font(family="Helvetica", size=10)

        val_titulo = tk.Label(self, text="Metodo de Ordenacion Shell", font=val_fuente_titulo, bg="#FDFBF7", fg="#5C4B51")
        val_titulo.pack(pady=10)

        self.canvas = tk.Canvas(self, width=520, height=220, bg="#FFFFFF", highlightthickness=1, highlightbackground="#E8DFD8")
        self.canvas.pack(pady=5)

        val_frame_texto = tk.Frame(self, bg="#FDFBF7")
        val_frame_texto.pack(pady=5, fill=tk.BOTH, expand=True, padx=20)

        self.texto_log = tk.Text(val_frame_texto, height=11, width=85, font=val_fuente_texto, bg="#FFFFFF", fg="#3A3A3A", relief=tk.SOLID, bd=1)
        self.texto_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        val_scrollbar = tk.Scrollbar(val_frame_texto, command=self.texto_log.yview)
        val_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.texto_log.config(yscrollcommand=val_scrollbar.set)

        val_frame_botones = tk.Frame(self, bg="#FDFBF7")
        val_frame_botones.pack(pady=12)

        self.btn_reiniciar = tk.Button(val_frame_botones, text="Reiniciar", font=val_fuente_texto, bg="#E8C5C8", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.reiniciar_simulacion)
        self.btn_reiniciar.pack(side=tk.LEFT, padx=8)

        self.btn_siguiente = tk.Button(val_frame_botones, text="Siguiente Paso", font=val_fuente_texto, bg="#D8E2DC", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.paso_shell)
        self.btn_siguiente.pack(side=tk.LEFT, padx=8)

        self.dibujar_barras()
        self.imprimir_inicio()

    def imprimir_inicio(self):
        self.texto_log.insert(tk.END, "Ejemplo\n\n")
        self.texto_log.insert(tk.END, f"Numeros almacenados en un array = {self.array_original}\n\n")
        self.texto_log.insert(tk.END, "Prueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Indices : numeros [0] = {self.numeros[0]}, numeros [1] = {self.numeros[1]}, numeros [2] = {self.numeros[2]}, numeros [3] = {self.numeros[3]}, numeros [4] = {self.numeros[4]}\n\n")
        self.texto_log.insert(tk.END, f"Pasada {self.pasada}: Incremento (gap) = {self.gap}\n\n")

    def dibujar_barras(self):
        self.canvas.delete("all")
        val_ancho_canvas = 520
        val_alto_canvas = 220
        val_num_barras = len(self.numeros)
        val_ancho_barra = 45
        val_espacio = 30
        val_ancho_total = val_num_barras * val_ancho_barra + (val_num_barras - 1) * val_espacio
        val_inicio_x = (val_ancho_canvas - val_ancho_total) / 2

        val_max_val = max(self.numeros) if self.numeros else 100

        for val_idx, val_val in enumerate(self.numeros):
            val_x0 = val_inicio_x + val_idx * (val_ancho_barra + val_espacio)
            val_altura_barra = (val_val / val_max_val) * 130
            val_y0 = val_alto_canvas - 45 - val_altura_barra
            val_x1 = val_x0 + val_ancho_barra
            val_y1 = val_alto_canvas - 45

            if val_idx == self.activo_idx1 or val_idx == self.activo_idx2:
                val_color = "#B5838D"
            else:
                val_color = "#E5989B"

            self.canvas.create_rectangle(val_x0, val_y0, val_x1, val_y1, fill=val_color, outline="#6D6875")
            self.canvas.create_text(val_x0 + val_ancho_barra/2, val_y0 - 12, text=str(val_val), font=("Helvetica", 10, "bold"), fill="#5C4B51")
            self.canvas.create_text(val_x0 + val_ancho_barra/2, val_alto_canvas - 25, text=f"[{val_idx}]", font=("Helvetica", 9), fill="#6D6875")

    def reiniciar_simulacion(self):
        self.reiniciar_estado()
        self.btn_siguiente.config(state=tk.NORMAL)
        self.texto_log.delete("1.0", tk.END)
        self.dibujar_barras()
        self.imprimir_inicio()

    def paso_shell(self):
        if self.gap <= 0:
            return

        if self.fase == "INICIO_PASADA":
            if self.i < self.n:
                self.temp = self.numeros[self.i]
                self.j = self.i
                self.texto_log.insert(tk.END, f"i = {self.i} (temp = {self.temp}):\n")
                self.fase = "COMPARAR"
            else:
                self.texto_log.insert(tk.END, f"Resultado Pasada {self.pasada}: {self.numeros}\n\n" + "-"*35 + "\n\n")
                self.gap //= 2
                self.pasada += 1
                self.i = self.gap
                if self.gap > 0:
                    self.texto_log.insert(tk.END, f"Pasada {self.pasada}: Incremento (gap) = {self.gap}\n\n")
                else:
                    self.texto_log.insert(tk.END, f"Resultado final: {self.numeros}\n")
                    self.btn_siguiente.config(state=tk.DISABLED)
                self.dibujar_barras()
                self.texto_log.see(tk.END)
                return

        if self.fase == "COMPARAR":
            if self.j >= self.gap and self.numeros[self.j - self.gap] > self.temp:
                self.activo_idx1 = self.j - self.gap
                self.activo_idx2 = self.j
                self.texto_log.insert(tk.END, f"  Compara con indice {self.j - self.gap} (j = {self.j}): ¿{self.numeros[self.j - self.gap]} > {self.temp}? Si. Desplaza {self.numeros[self.j - self.gap]} a la posicion {self.j} -> ")
                self.numeros[self.j] = self.numeros[self.j - self.gap]
                self.j -= self.gap
                self.texto_log.insert(tk.END, f"{self.numeros}\n")
            else:
                val_idx_comp = self.j - self.gap if self.j >= self.gap else 0
                self.activo_idx1 = val_idx_comp
                self.activo_idx2 = self.j
                if self.j >= self.gap:
                    self.texto_log.insert(tk.END, f"  Compara con indice {self.j - self.gap} (j = {self.j}): ¿{self.numeros[self.j - self.gap]} > {self.temp}? No.\n")
                
                if self.j == self.i:
                    self.texto_log.insert(tk.END, f"  Se mantiene -> {self.numeros}\n\n")
                else:
                    self.numeros[self.j] = self.temp
                    self.texto_log.insert(tk.END, f"  Inserta temp en posicion {self.j} -> {self.numeros}\n\n")
                
                self.i += 1
                self.fase = "INICIO_PASADA"
                self.activo_idx1 = -1
                self.activo_idx2 = -1

        self.dibujar_barras()
        self.texto_log.see(tk.END)

if __name__ == "__main__":
    val_app = VisualizadorShell()
    val_app.mainloop()
