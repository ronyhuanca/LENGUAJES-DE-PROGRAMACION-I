
import tkinter as tk
from tkinter import ttk

# PALETA DE COLORES
FIJO_MORADO = "#8B5CF6"
FIJO_MORADO_OSCURO = "#5B3A9E"
FIJO_AZUL = "#60A5FA"
FIJO_ROSA = "#F472B6"
FIJO_FONDO = "#F5F0FF"
FIJO_BLANCO = "#FFFFFF"
FIJO_TEXTO = "#49376B"

class TorresHanoi:

    def __init__(self, val_ventana):
        self.ventana = val_ventana
        self.ventana.title("Torres de Hanoi")
        self.ventana.geometry("850x620")
        self.ventana.configure(bg=FIJO_FONDO)
        self.ventana.resizable(False, False)

        self.discos = 3
        self.varillas = [[], [], []]
        self.movimientos = []
        self.paso = 0
        self.ejecutando = False

        self.crear_interfaz()
        self.iniciar_juego()

    def crear_interfaz(self):

        val_titulo = tk.Label(
            self.ventana,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg=FIJO_FONDO,
            fg=FIJO_MORADO_OSCURO
        )
        val_titulo.pack(pady=15)

        val_subtitulo = tk.Label(
            self.ventana,
            text="Resuelve el desafío paso a paso",
            font=("Arial", 11),
            bg=FIJO_FONDO,
            fg=FIJO_TEXTO
        )
        val_subtitulo.pack()

        # PANEL DE CONFIGURACION
        val_panel = tk.Frame(self.ventana, bg=FIJO_FONDO)
        val_panel.pack(pady=15)

        tk.Label(
            val_panel,
            text="Cantidad de discos:",
            bg=FIJO_FONDO,
            fg=FIJO_TEXTO,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=8)

        self.selector = tk.Spinbox(
            val_panel,
            from_=1,
            to=6,
            width=5,
            font=("Arial", 12),
            justify="center",
            command=self.iniciar_juego
        )
        self.selector.pack(side="left")

        # AREA DE DIBUJO
        self.canvas = tk.Canvas(
            self.ventana,
            width=790,
            height=330,
            bg=FIJO_BLANCO,
            highlightthickness=2,
            highlightbackground="#DCCBFF"
        )
        self.canvas.pack(pady=10)

        # INFORMACION
        self.estado = tk.Label(
            self.ventana,
            text="Presiona INICIAR para comenzar",
            font=("Arial", 12, "bold"),
            bg=FIJO_FONDO,
            fg=FIJO_MORADO_OSCURO
        )
        self.estado.pack(pady=5)

        self.contador = tk.Label(
            self.ventana,
            text="Movimientos: 0",
            font=("Arial", 11),
            bg=FIJO_FONDO,
            fg=FIJO_TEXTO
        )
        self.contador.pack()

        # BOTONES
        val_botones = tk.Frame(self.ventana, bg=FIJO_FONDO)
        val_botones.pack(pady=15)

        tk.Button(
            val_botones,
            text="▶ INICIAR",
            bg=FIJO_MORADO,
            fg=FIJO_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar
        ).pack(side="left", padx=8)

        tk.Button(
            val_botones,
            text="↻ REINICIAR",
            bg=FIJO_AZUL,
            fg=FIJO_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar_juego
        ).pack(side="left", padx=8)

        tk.Label(
            self.ventana,
            text="A: Origen       B: Auxiliar       C: Destino",
            bg=FIJO_FONDO,
            fg=FIJO_MORADO_OSCURO,
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    # PREPARAR EL JUEGO
    def iniciar_juego(self):

        if self.ejecutando:
            self.ventana.after_cancel(self.temporizador)
            self.ejecutando = False

        self.discos = int(self.selector.get())
        self.varillas = [list(range(self.discos, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0

        self.dibujar()

        self.estado.config(text="Listo para comenzar")
        self.contador.config(text="Movimientos: 0")

    # ALGORITMO RECURSIVO
    def hanoi(self, val_n, val_origen, val_auxiliar, val_destino):

        if val_n == 1:
            self.movimientos.append((val_origen, val_destino))

        else:
            self.hanoi(val_n - 1, val_origen, val_destino, val_auxiliar)

            self.movimientos.append((val_origen, val_destino))

            self.hanoi(val_n - 1, val_auxiliar, val_origen, val_destino)

    # INICIAR LA RESOLUCION
    def iniciar(self):

        if self.ejecutando:
            return

        self.iniciar_juego()

        self.hanoi(
            self.discos,
            0,
            1,
            2
        )

        self.ejecutando = True
        self.estado.config(text="Resolviendo las torres...")
        self.animar()

    # ANIMACION DE MOVIMIENTOS
    def animar(self):

        if self.paso < len(self.movimientos):

            val_origen, val_destino = self.movimientos[self.paso]

            val_disco = self.varillas[val_origen].pop()
            self.varillas[val_destino].append(val_disco)

            self.paso += 1

            self.dibujar()

            self.contador.config(
                text=f"Movimientos: {self.paso} / {len(self.movimientos)}"
            )

            self.estado.config(
                text=f"Disco {val_disco}: {chr(65+val_origen)} → {chr(65+val_destino)}"
            )

            self.temporizador = self.ventana.after(
                650, self.animar
            )

        else:
            self.ejecutando = False
            self.estado.config(
                text="¡Desafío completado!"
            )

    # DIBUJAR LAS TORRES Y LOS DISCOS
    def dibujar(self):

        self.canvas.delete("all")

        val_posiciones = [150, 395, 640]
        val_base = 275

        val_colores = [
            FIJO_MORADO,
            FIJO_AZUL,
            FIJO_ROSA,
            "#A78BFA",
            "#38BDF8",
            "#F9A8D4"
        ]

        # BASE Y VARILLAS
        for val_i, val_x in enumerate(val_posiciones):

            self.canvas.create_line(
                val_x - 95, val_base,
                val_x + 95, val_base,
                fill=FIJO_MORADO_OSCURO,
                width=5
            )

            self.canvas.create_line(
                val_x, 65,
                val_x, val_base,
                fill="#C4B5FD",
                width=7
            )

            self.canvas.create_text(
                val_x, 300,
                text=chr(65 + val_i),
                fill=FIJO_MORADO_OSCURO,
                font=("Arial", 15, "bold")
            )

        # DIBUJAR DISCOS
        for val_i, val_varilla in enumerate(self.varillas):

            val_x = val_posiciones[val_i]

            for val_nivel, val_disco in enumerate(val_varilla):

                val_ancho = 35 + val_disco * 22
                val_y = val_base - (val_nivel + 1) * 24

                val_color = val_colores[(val_disco - 1) % len(val_colores)]

                self.canvas.create_rectangle(
                    val_x - val_ancho // 2,
                    val_y - 10,
                    val_x + val_ancho // 2,
                    val_y + 10,
                    fill=val_color,
                    outline=FIJO_BLANCO,
                    width=2
                )

                self.canvas.create_text(
                    val_x, val_y,
                    text=str(val_disco),
                    fill=FIJO_BLANCO,
                    font=("Arial", 10, "bold")
                )


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":

    val_ventana = tk.Tk()
    val_aplicacion = TorresHanoi(val_ventana)
    val_ventana.mainloop()
