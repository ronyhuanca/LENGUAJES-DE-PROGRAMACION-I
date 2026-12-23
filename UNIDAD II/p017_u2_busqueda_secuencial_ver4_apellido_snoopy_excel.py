import random
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import openpyxl

# Lista global para almacenar los registros activos (hasta 10)
val_registros = []
val_ultimo_resultado_texto = ""
val_ultimo_apellido_buscado = ""


# --- DIBUJO Y ANIMACIÓN DE SNOOPY EN CANVAS NATIVO ---
class SnoopyAnimado(tk.Canvas):

  def __init__(self, val_master, **val_kwargs):
    super().__init__(
        val_master, width=120, height=110, highlightthickness=0, **val_kwargs
    )
    self.oreja_arriba = False
    self.dibujar_snoopy()
    self.animar()

  def dibujar_snoopy(self):
    self.delete("all")
    # Sombra suave pastel
    self.create_oval(25, 92, 95, 104, fill="#F8C8DC", outline="")

    # Cuerpo / Cuello y collar rojo
    self.create_oval(45, 72, 75, 96, fill="#FFFFFF", outline="#222222", width=2)
    self.create_rectangle(
        47, 73, 73, 79, fill="#E63946", outline="#222222", width=1.5
    )

    # Cabeza (hocico y cráneo)
    self.create_oval(24, 34, 72, 68, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(46, 20, 88, 66, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(32, 36, 78, 65, fill="#FFFFFF", outline="")

    # Nariz negra brillante
    self.create_oval(20, 42, 31, 51, fill="#222222", outline="#222222")
    self.create_oval(22, 44, 25, 46, fill="#FFFFFF", outline="")

    # Sonrisa tierna
    self.create_arc(
        30, 45, 58, 62, start=200, extent=130, style=tk.ARC, width=2
    )

    # Ojito
    self.create_oval(52, 35, 56, 42, fill="#222222", outline="")

    # Oreja animada
    if self.oreja_arriba:
      self.create_oval(
          68, 32, 96, 62, fill="#222222", outline="#222222", width=2
      )
      self.create_text(
          98, 22, text="<3", fill="#FF69B4", font=("Segoe UI", 10, "bold")
      )
    else:
      self.create_oval(
          66, 38, 86, 76, fill="#222222", outline="#222222", width=2
      )

  def animar(self):
    self.oreja_arriba = not self.oreja_arriba
    self.dibujar_snoopy()
    self.after(650, self.animar)


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_por_apellido_paterno(val_lista_registros, val_apellido_buscar):
  val_resultados_texto = ""
  val_encontrado = 0
  val_n = len(val_lista_registros)

  val_resultados_texto += f"{'iteracion':<12} {'i':<6} {'Apellido Paterno':<18}\n"
  val_resultados_texto += (
      "------------------------------------------------------------\n"
  )

  for val_i in range(val_n):
    val_iteracion = val_i + 1
    val_reg = val_lista_registros[val_i]
    val_paterno_actual = val_reg["paterno"]

    val_coincide = val_paterno_actual.strip().lower() == val_apellido_buscar.strip().lower()

    if val_coincide:
      val_resultados_texto += (
          f"{val_iteracion:<12} {val_i:<6} {val_paterno_actual:<18}    Si\n"
      )
      val_resultados_texto += "\nElemento encontrado:\n"
      val_resultados_texto += f"indice: {val_i}\n"
      val_resultados_texto += f"iteracion: {val_iteracion}\n"
      val_resultados_texto += (
          f"contenido: DNI: {val_reg['dni']} | Apellidos y Nombres: {val_reg['paterno']}"
          f" {val_reg['materno']}, {val_reg['nombre']}\n"
      )
      val_encontrado = 1
      break
    else:
      val_resultados_texto += (
          f"{val_iteracion:<12} {val_i:<6} {val_paterno_actual:<18}    No\n"
      )

  if val_encontrado == 0:
    val_resultados_texto += (
        f"\nEl apellido paterno '{val_apellido_buscar}' no se encuentra en los"
        " registros.\n"
    )

  return val_resultados_texto


# --- CARGAR EXCEL Y EXTRAER 10 ALEATORIOS ---
def cargar_desde_excel():
  animar_boton(val_btn_excel, "#E6E6FA", "#FFB6C1")
  val_ruta_archivo = filedialog.askopenfilename(
      title="Seleccionar archivo Excel",
      filetypes=[("Archivos Excel", "*.xlsx")],
  )
  if not val_ruta_archivo:
    return

  try:
    val_wb = openpyxl.load_workbook(val_ruta_archivo, data_only=True)
    val_hoja = val_wb.active
    val_todos_los_datos = []

    for val_idx, val_fila in enumerate(val_hoja.iter_rows(values_only=True)):
      if not val_fila or len(val_fila) < 4:
        continue
      if val_idx == 0 and str(val_fila[0]).strip().lower() in ["dni", "codigo", "id"]:
        continue

      val_dni = str(val_fila[0]).strip() if val_fila[0] is not None else ""
      val_paterno = str(val_fila[1]).strip() if val_fila[1] is not None else ""
      val_materno = str(val_fila[2]).strip() if val_fila[2] is not None else ""
      val_nombre = str(val_fila[3]).strip() if val_fila[3] is not None else ""

      if val_dni and val_paterno and val_nombre:
        val_todos_los_datos.append((val_dni, val_paterno, val_materno, val_nombre))

    if not val_todos_los_datos:
      messagebox.showerror(
          "Error",
          "No se encontraron filas validas (Columnas: DNI, Paterno, Materno,"
          " Nombre).",
      )
      return

    val_cantidad_muestra = min(10, len(val_todos_los_datos))
    val_seleccionados = random.sample(val_todos_los_datos, val_cantidad_muestra)

    for val_i in range(10):
      val_entradas_dni[val_i].delete(0, tk.END)
      val_entradas_paterno[val_i].delete(0, tk.END)
      val_entradas_materno[val_i].delete(0, tk.END)
      val_entradas_nombre[val_i].delete(0, tk.END)

      if val_i < len(val_seleccionados):
        val_entradas_dni[val_i].insert(0, val_seleccionados[val_i][0])
        val_entradas_paterno[val_i].insert(0, val_seleccionados[val_i][1])
        val_entradas_materno[val_i].insert(0, val_seleccionados[val_i][2])
        val_entradas_nombre[val_i].insert(0, val_seleccionados[val_i][3])

    guardar_registros(silencioso=True)
    messagebox.showinfo(
        "Excel Cargado",
        f"Se leyeron {len(val_todos_los_datos)} registros y se seleccionaron"
        f" {val_cantidad_muestra} aleatorios.",
    )
  except Exception as e:
    messagebox.showerror("Error al leer Excel", f"Detalle: {e}")


# --- EXPORTAR RESULTADO DE BÚSQUEDA A PDF ---
def descargar_pdf():
  animar_boton(btn_pdf, "#FFD1DC", "#D8BFD8")
  if not val_ultimo_resultado_texto:
    messagebox.showwarning(
        "Sin datos", "Primero realice una busqueda para poder descargar el PDF."
    )
    return

  val_ruta_guardado = filedialog.asksaveasfilename(
      defaultextension=".pdf",
      filetypes=[("Archivo PDF", "*.pdf")],
      initialfile=f"Busqueda_{val_ultimo_apellido_buscado}.pdf",
      title="Guardar reporte en PDF",
  )
  if not val_ruta_guardado:
    return

  try:
    val_pdf = FPDF()
    val_pdf.add_page()

    val_pdf.set_fill_color(255, 228, 225)
    val_pdf.set_text_color(138, 43, 226)
    val_pdf.set_font("Arial", "B", 15)
    val_pdf.cell(
        0,
        12,
        "Reporte de Busqueda Secuencial",
        ln=True,
        align="C",
        fill=True,
    )
    val_pdf.ln(6)

    val_pdf.set_text_color(40, 40, 40)
    val_pdf.set_font("Courier", size=10)

    for val_linea in val_ultimo_resultado_texto.split("\n"):
      val_linea_segura = val_linea.encode("latin-1", "replace").decode("latin-1")
      val_pdf.cell(0, 6, val_linea_segura, ln=True)

    val_pdf.output(val_ruta_guardado)
    messagebox.showinfo(
        "PDF Guardado", "El reporte PDF se descargo correctamente."
    )
  except Exception as e:
    messagebox.showerror("Error", f"No se pudo generar el PDF: {e}")


# --- ANIMACIONES DE INTERFAZ ---
def animar_boton(val_btn, val_color_original, val_color_animacion):
  val_btn.config(bg=val_color_animacion)
  val_root.after(120, lambda: val_btn.config(bg="#FFFFFF"))
  val_root.after(240, lambda: val_btn.config(bg=val_color_original))


def mostrar_texto_animado(val_texto_completo, val_index=0):
  if val_index == 0:
    txt_resultado.config(state=tk.NORMAL)
    txt_resultado.delete("1.0", tk.END)

  if val_index < len(val_texto_completo):
    txt_resultado.insert(tk.END, val_texto_completo[val_index])
    txt_resultado.see(tk.END)
    val_root.after(4, lambda: mostrar_texto_animado(val_texto_completo, val_index + 1))
  else:
    txt_resultado.config(state=tk.DISABLED)


# --- GUARDAR Y BUSCAR ---
def guardar_registros(silencioso=False):
  global val_registros
  val_registros = []
  if not silencioso:
    animar_boton(btn_guardar, "#D8BFD8", "#FFB6C1")

  for val_i in range(10):
    val_dni = val_entradas_dni[val_i].get().strip()
    val_paterno = val_entradas_paterno[val_i].get().strip()
    val_materno = val_entradas_materno[val_i].get().strip()
    val_nombre = val_entradas_nombre[val_i].get().strip()

    if val_dni and val_paterno and val_nombre:
      val_registros.append({
          "dni": val_dni,
          "paterno": val_paterno,
          "materno": val_materno,
          "nombre": val_nombre,
      })

  if not val_registros:
    if not silencioso:
      messagebox.showerror("Error", "Debe ingresar al menos un registro valido.")
    return

  if not silencioso:
    messagebox.showinfo(
        "Exito", f"Se guardaron {len(val_registros)} registros activos."
    )


def ejecutar_busqueda():
  global val_ultimo_resultado_texto, val_ultimo_apellido_buscado
  animar_boton(btn_ejecutar, "#D8BFD8", "#FFB6C1")

  if not val_registros:
    guardar_registros(silencioso=True)
    if not val_registros:
      messagebox.showwarning(
          "Advertencia", "Cargue un Excel o ingrese datos primero."
      )
      return

  val_apellido_buscar = entrada_buscar.get().strip()
  if not val_apellido_buscar:
    messagebox.showerror("Error", "Ingrese un apellido paterno para buscar.")
    return

  val_texto_inicial = (
      f"Registros activos en memoria: {len(val_registros)} elementos\n"
      f"Buscar Apellido Paterno: {val_apellido_buscar}\n\n"
  )
  val_salida_tabla = buscar_por_apellido_paterno(val_registros, val_apellido_buscar)

  val_ultimo_apellido_buscado = val_apellido_buscar
  val_ultimo_resultado_texto = val_texto_inicial + val_salida_tabla

  mostrar_texto_animado(val_ultimo_resultado_texto)


# --- CONFIGURACIÓN DE LA VENTANA PRINCIPAL ---
val_root = tk.Tk()
val_root.title("Busqueda Secuencial - Snoopy & Excel")
val_root.geometry("780x880")
val_root.config(bg="#FFF0F5")

val_frame_header = tk.Frame(val_root, bg="#FFE4E1", bd=2, relief="groove")
val_frame_header.pack(pady=10, fill="x", padx=15)

val_snoopy = SnoopyAnimado(val_frame_header, bg="#FFE4E1")
val_snoopy.pack(side=tk.LEFT, padx=15)

val_frame_titulos = tk.Frame(val_frame_header, bg="#FFE4E1")
val_frame_titulos.pack(side=tk.LEFT, expand=True, fill="both", pady=10)

val_lbl_titulo = tk.Label(
    val_frame_titulos,
    text="Busqueda Secuencial Interactiva",
    font=("Segoe UI", 16, "bold"),
    bg="#FFE4E1",
    fg="#8A2BE2",
)
val_lbl_titulo.pack(anchor="w")

val_lbl_subtitulo = tk.Label(
    val_frame_titulos,
    text="Importacion aleatoria desde Excel (10 registros) y reporte PDF",
    font=("Segoe UI", 9, "italic"),
    bg="#FFE4E1",
    fg="#6A5ACD",
)
val_lbl_subtitulo.pack(anchor="w", pady=2)

val_btn_excel = tk.Button(
    val_frame_titulos,
    text="Adjuntar Excel (.xlsx) - 10 Aleatorios",
    command=cargar_desde_excel,
    bg="#E6E6FA",
    fg="#4B0082",
    font=("Segoe UI", 9, "bold"),
    padx=10,
    pady=4,
    relief="raised",
)
val_btn_excel.pack(anchor="w", pady=6)

val_frame_form = tk.LabelFrame(
    val_root,
    text=" Muestra Activa (10 Registros) ",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=8,
)
val_frame_form.pack(pady=4, padx=15, fill="x")

tk.Label(
    val_frame_form, text="DNI", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=1, padx=5)
tk.Label(
    val_frame_form, text="A. Paterno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=2, padx=5)
tk.Label(
    val_frame_form, text="A. Materno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=3, padx=5)
tk.Label(
    val_frame_form,
    text="Nombres",
    bg="#FFE4E1",
    font=("Segoe UI", 9, "bold"),
).grid(row=0, column=4, padx=5)

val_entradas_dni = []
val_entradas_paterno = []
val_entradas_materno = []
val_entradas_nombre = []

val_ejemplos_iniciales = [
    ("45123456", "Churata", "Yucra", "Licia D' Aline"),
    ("78451236", "Mamani", "Roque", "Reynaldo"),
    ("12345678", "Condori", "Vilca", "Jorge Luis"),
    ("98765432", "Perez", "Gomez", "Ana Maria"),
    ("45678912", "Quispe", "Flores", "Carlos Alberto"),
]

for val_i in range(10):
  tk.Label(
      val_frame_form, text=f"[{val_i}]", bg="#FFE4E1", font=("Segoe UI", 8, "bold")
  ).grid(row=val_i + 1, column=0, sticky="w", pady=2)

  val_e_dni = tk.Entry(val_frame_form, width=11, font=("Segoe UI", 9))
  val_e_dni.grid(row=val_i + 1, column=1, padx=5, pady=2)
  val_entradas_dni.append(val_e_dni)

  val_e_pat = tk.Entry(val_frame_form, width=14, font=("Segoe UI", 9))
  val_e_pat.grid(row=val_i + 1, column=2, padx=5, pady=2)
  val_entradas_paterno.append(val_e_pat)

  val_e_mat = tk.Entry(val_frame_form, width=14, font=("Segoe UI", 9))
  val_e_mat