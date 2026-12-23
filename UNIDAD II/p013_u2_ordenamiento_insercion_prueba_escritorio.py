import tkinter as tk

class VisualizadorInsercion:
    def __init__(self, val_raiz):
        self.raiz = val_raiz
        self.raiz.title("Ordenamiento por Insercion")
        self.raiz.geometry("600x560")
        self.raiz.configure(bg="#fcf5f7")
        
        # Datos iniciales basados en tu codigo de C++
        self.arr = [64, 25, 12, 22, 11]
        self.n = len(self.arr)
        
        # Generar los pasos para la prueba de escritorio
        self.pasos = []
        self.generar_pasos()
        self.indice_paso = 0
        
        # Canvas para representar las barras verticales
        self.canvas = tk.Canvas(val_raiz, width=520, height=200, bg="#ffffff", highlightthickness=1, highlightbackground="#e0c2cb")
        self.canvas.pack(pady=15)
        
        # Area de texto para la prueba de escritorio abajo
        self.texto_log = tk.Text(val_raiz, height=12, width=70, bg="#ffffff", fg="#4a3b40", font=("Consolas", 9))
        self.texto_log.pack(pady=5)
        
        # Boton para avanzar en el ordenamiento
        self.boton = tk.Button(val_raiz, text="Siguiente Paso", command=self.siguiente_paso, bg="#d87093", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=5)
        self.boton.pack(pady=10)
        
        # Mostrar el estado inicial
        self.actualizar_vista()

    def generar_pasos(self):
        val_arr = list(self.arr)
        self.pasos.append({
            "array": list(val_arr),
            "mensaje": f"Array inicial: {val_arr}"
        })
        for val_i in range(1, self.n):
            val_key = val_arr[val_i]
            val_j = val_i - 1
            self.pasos.append({
                "array": list(val_arr),
                "mensaje": f"Pasada {val_i} (key = {val_key}):"
            })
            while val_j >= 0 and val_arr[val_j] > val_key:
                self.pasos.append({
                    "array": list(val_arr),
                    "mensaje": f"  {val_arr[val_j]} > {val_key} -> Desplaza {val_arr[val_j]} a la derecha"
                })
                val_arr[val_j + 1] = val_arr[val_j]
                val_j = val_j - 1
            val_arr[val_j + 1] = val_key
            self.pasos.append({
                "array": list(val_arr),
                "mensaje": f"  Estado actual: {val_arr}\n"
            })
        self.pasos.append({
            "array": list(val_arr),
            "mensaje": f"Array final ordenado: {val_arr}"
        })

    def actualizar_vista(self):
        if self.indice_paso < len(self.pasos):
            val_paso = self.pasos[self.indice_paso]
            self.dibujar_barras(val_paso["array"])
            self.texto_log.insert(tk.END, val_paso["mensaje"] + "\n")
            self.texto_log.see(tk.END)
            self.indice_paso += 1
        else:
            self.boton.config(state=tk.DISABLED, text="Ordenamiento Finalizado")

    def siguiente_paso(self):
        self.actualizar_vista()

    def dibujar_barras(self, val_arreglo_actual):
        self.canvas.delete("all")
        val_max_val = max(self.arr)
        val_ancho_canvas = 520
        val_n = len(val_arreglo_actual)
        val_ancho_barra = val_ancho_canvas // val_n - 15
        
        for val_idx, val_val in enumerate(val_arreglo_actual):
            val_x0 = val_idx * (val_ancho_barra + 15) + 25
            val_y0 = 180 - (val_val / val_max_val) * 130
            val_x1 = val_x0 + val_ancho_barra
            val_y1 = 180
            
            # Dibujar barra vertical
            self.canvas.create_rectangle(val_x0, val_y0, val_x1, val_y1, fill="#d87093", outline="#c71585")
            # Mostrar el valor numerico encima de la barra
            self.canvas.create_text(val_x0 + val_ancho_barra / 2, val_y0 - 10, text=str(val_val), font=("Arial", 10, "bold"), fill="#555555")

if __name__ == "__main__":
    val_raiz = tk.Tk()
    val_app = VisualizadorInsercion(val_raiz)
    val_raiz.mainloop()
