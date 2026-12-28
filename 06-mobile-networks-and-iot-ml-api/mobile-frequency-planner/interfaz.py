import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import logica_calculos as logica

# Valida que la entrada del usuario sea un número positivo
def validar_numeros(entrada, mensaje_error):
    try:
        valor = float(entrada.get())
        if valor < 0:
            mensaje_error.config(text="El valor debe ser positivo.", bootstyle="danger")
        else:
            mensaje_error.config(text="✓ Valor válido", bootstyle="success")
    except ValueError:
        if entrada.get() != "":
            mensaje_error.config(text="Debe ingresar un valor numérico.", bootstyle="danger")

# Valida que el factor de atenuación esté dentro del rango permitido
def validar_n(event, entrada_n, mensaje_error_n):
    try:
        valor = float(entrada_n.get())
        if valor < 2.7 or valor > 5:
            mensaje_error_n.config(text="n debe estar entre 2.7 y 5.", bootstyle="danger")
        else:
            mensaje_error_n.config(text="✓ Valor válido", bootstyle="success")
    except ValueError:
        if entrada_n.get() != "":
            mensaje_error_n.config(text="Debe ingresar un valor numérico.", bootstyle="danger")

# Valida visualmente si el valor ingresado corresponde a un clúster válido
def validar_j(event, entrada_j, mensaje_error_j):
    try:
        valor = int(entrada_j.get())
        if logica.es_numero_rombico(valor):
            mensaje_error_j.config(text="✓ Número rómbico válido", bootstyle="success")
        else:
            mensaje_error_j.config(text="Debe ser un número rómbico.", bootstyle="danger")
    except ValueError:
        if entrada_j.get() != "":
            mensaje_error_j.config(text="Debe ingresar un valor entero.", bootstyle="danger")

# Extrae datos de la interfaz, llama a la lógica matemática y muestra resultados
def procesar_calculo(tecnologia, ancho_banda_var, ent_radio, ent_j, ent_n, ent_sec, ent_q, lbl_resultados, lbl_rp, tabla_widget):
    try:
        # Verifica que ningún campo de entrada esté vacío
        if not all([ent_radio.get(), ent_j.get(), ent_n.get(), ent_q.get()]):
            messagebox.showwarning("Campos incompletos", "Por favor, llene todos los campos antes de calcular.")
            return

        # Prepara las variables para enviarlas al módulo matemático
        bw_mhz = int(ancho_banda_var.get().replace("MHz", ""))
        radio = float(ent_radio.get())
        j = float(ent_j.get())
        n = float(ent_n.get())
        sec = int(ent_sec.get())
        q = float(ent_q.get())

        # Ejecuta la lógica matemática
        res = logica.calcular_parametros_red(tecnologia, bw_mhz, radio, j, n, sec, q)

        # Prepara los resultados numéricos para la interfaz
        valores_texto = [
            res["nro_subportadoras"],
            f"{res['D']:.2f} Km",
            f"{res['Sr']:.2f} Km²",
            f"{res['area_total']:.2f} Km²",
            f"{res['rpf']:.2f} dB",
            res["freq_sector"],
            res["canal_sector"],
            res["canal_celda"],
            res["canal_cluster"],
            res["canal_total"],
        ]

        # Actualiza las etiquetas de la derecha
        for i, val in enumerate(valores_texto):
            lbl_resultados[i].config(text=str(val))

        # Actualiza el mensaje de viabilidad con su respectivo color
        bootstyle_rp = "success" if res["es_viable"] else "warning"
        lbl_rp.config(text=res["mensaje_viabilidad"], bootstyle=bootstyle_rp)

        # Obtiene los datos estructurados para la matriz
        cabeceras, fila_k, datos = logica.generar_matriz_frecuencias(res["nro_subportadoras"], j, sec)
        
        # Limpia la tabla existente
        for item in tabla_widget.get_children():
            tabla_widget.delete(item)

        # Configura las nuevas columnas
        tabla_widget["columns"] = cabeceras
        for col in cabeceras:
            tabla_widget.heading(col, text=col)
            tabla_widget.column(col, width=80, anchor=CENTER, stretch=True)

        # Inserta la fila inicial k con color destacado y luego los números
        tabla_widget.insert('', 'end', values=fila_k, tags=('k_row',))
        for i, fila in enumerate(datos):
            tags = ('oddrow',) if i % 2 == 0 else ('evenrow',)
            tabla_widget.insert('', 'end', values=fila, tags=tags)

    except ValueError as e:
        messagebox.showerror("Error de Validación", str(e))
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error inesperado: {str(e)}")

# Construye y muestra la ventana de cálculos para una tecnología específica
def crear_ventana_configuracion(tecnologia_completa):
    ventana = tb.Toplevel(title=f"Configuración {tecnologia_completa}")
    ventana.geometry("1400x900")
    
    # Configura los estilos personalizados para la matriz
    style = tb.Style()
    style.configure("Custom.Treeview", font=("Segoe UI", 12, "bold"), rowheight=45) 
    style.configure("Custom.Treeview.Heading", font=("Segoe UI", 13, "bold"), foreground="black", background="#81d4fa")
    style.map("Custom.Treeview.Heading", background=[('active', '#4fc3f7')], foreground=[('active', 'black')])

    # Distribución espacial de los paneles principales
    frame_izq = tb.Frame(ventana, padding=10)
    frame_izq.place(relx=0.02, rely=0.02, relwidth=0.45, relheight=0.58)

    frame_der = tb.Frame(ventana, padding=10)
    frame_der.place(relx=0.5, rely=0.02, relwidth=0.48, relheight=0.58)
    
    frame_tabla = tb.Frame(ventana, padding=10)
    frame_tabla.place(relx=0.02, rely=0.52, relwidth=0.96, relheight=0.46) 

    fuente_lbl = ("Segoe UI", 13)

    # Construcción de las entradas de usuario en el panel izquierdo
    tb.Label(frame_izq, text="Parámetros de Entrada", font=("Segoe UI", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=(0,5), sticky="w")

    tb.Label(frame_izq, text="Ancho de banda:", font=fuente_lbl).grid(row=1, column=0, pady=4, sticky="w")
    ancho_banda_var = tb.StringVar(value="5MHz" if "1G" in tecnologia_completa else "10MHz")
    frame_rb = tb.Frame(frame_izq)
    frame_rb.grid(row=1, column=1, sticky="w")
    
    opciones_bw = ["5 MHz", "10 MHz"] if "1G" in tecnologia_completa else ["10 MHz", "15 MHz", "25 MHz"]
    for val in opciones_bw:
        val_str = val.replace(" ", "")
        tb.Radiobutton(frame_rb, text=val, variable=ancho_banda_var, value=val_str, bootstyle="info").pack(side=LEFT, padx=5)

    sub_bw = "30 KHz" if "1G" in tecnologia_completa else "200 KHz"
    tb.Label(frame_izq, text=f"Ancho de banda subportadoras (Δf): {sub_bw}", font=fuente_lbl, foreground="#4db8ff").grid(row=2, column=0, columnspan=2, pady=4, sticky="w")

    tb.Label(frame_izq, text="Radio de cobertura (R) [Km]:", font=fuente_lbl).grid(row=3, column=0, pady=4, sticky="w")
    entrada_radio = tb.Entry(frame_izq, font=fuente_lbl, width=15)
    entrada_radio.grid(row=3, column=1, pady=4, sticky="w")
    msg_radio = tb.Label(frame_izq, text="", font=("Segoe UI", 8))
    msg_radio.grid(row=4, column=1, sticky="w")
    entrada_radio.bind("<KeyRelease>", lambda e: validar_numeros(entrada_radio, msg_radio))

    tb.Label(frame_izq, text="Valor del clúster (J):", font=fuente_lbl).grid(row=5, column=0, pady=4, sticky="w")
    entrada_j = tb.Entry(frame_izq, font=fuente_lbl, width=15)
    entrada_j.grid(row=5, column=1, pady=4, sticky="w")
    msg_j = tb.Label(frame_izq, text="", font=("Segoe UI", 8))
    msg_j.grid(row=6, column=1, sticky="w")
    entrada_j.bind("<KeyRelease>", lambda e: validar_j(e, entrada_j, msg_j))

    tb.Label(frame_izq, text="Constante de propagación (n) [2.7 ≤ n ≤ 5]:", font=fuente_lbl).grid(row=7, column=0, pady=4, sticky="w")
    entrada_n = tb.Entry(frame_izq, font=fuente_lbl, width=15)
    entrada_n.grid(row=7, column=1, pady=4, sticky="w")
    msg_n = tb.Label(frame_izq, text="", font=("Segoe UI", 8))
    msg_n.grid(row=8, column=1, sticky="w")
    entrada_n.bind("<KeyRelease>", lambda e: validar_n(e, entrada_n, msg_n))

    tb.Label(frame_izq, text="Número de sectores:", font=fuente_lbl).grid(row=9, column=0, pady=4, sticky="w")
    sectores_var = tb.StringVar(value="1")
    frame_sec = tb.Frame(frame_izq)
    frame_sec.grid(row=9, column=1, sticky="w")
    tb.Radiobutton(frame_sec, text="1 (Omnidireccional)", variable=sectores_var, value="1", bootstyle="info").pack(side=LEFT, padx=5)
    tb.Radiobutton(frame_sec, text="3 (Sectorizado)", variable=sectores_var, value="3", bootstyle="info").pack(side=LEFT, padx=5)

    tb.Label(frame_izq, text="Factor de escala del área (Q):", font=fuente_lbl).grid(row=10, column=0, pady=4, sticky="w")
    entrada_q = tb.Entry(frame_izq, font=fuente_lbl, width=15)
    entrada_q.grid(row=10, column=1, pady=4, sticky="w")
    msg_q = tb.Label(frame_izq, text="", font=("Segoe UI", 8))
    msg_q.grid(row=11, column=1, sticky="w")
    entrada_q.bind("<KeyRelease>", lambda e: validar_numeros(entrada_q, msg_q))

    # Construcción de los textos de salida en el panel derecho
    tb.Label(frame_der, text="Resultados Analíticos", font=("Segoe UI", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=(0,5), sticky="w")

    subtitulos = [
        "Número de subportadoras (S\u209C):",
        "Distancia de reutilización (D):",
        "Área del clúster (S\u1D63):",
        "Área total cubierta (A\u209C):",
        "Relación de protección (r\u209A):",
        "Frecuencias por sector:",
        "Canales por sector:",
        "Canales por celda:",
        "Canales por cluster:",
        "Canales por área de servicio:"
    ]

    resultado_labels = []
    for i, subtitulo in enumerate(subtitulos):
        tb.Label(frame_der, text=subtitulo, font=fuente_lbl).grid(row=i+1, column=0, padx=10, pady=2, sticky="w")
        lbl_res = tb.Label(frame_der, text="---", font=("Segoe UI", 11, "bold"), foreground="#00e676")
        lbl_res.grid(row=i+1, column=1, padx=10, pady=2, sticky="w")
        resultado_labels.append(lbl_res)

    mensaje_rp = tb.Label(frame_der, text="", font=("Segoe UI", 12, "bold"))
    mensaje_rp.grid(row=len(subtitulos)+2, column=0, columnspan=2, pady=5)

    # Construcción de la tabla (Treeview) para mostrar la matriz
    tabla = tb.Treeview(frame_tabla, show="headings", style="Custom.Treeview")
    scrollbar_y = tb.Scrollbar(frame_tabla, orient=VERTICAL, command=tabla.yview)
    scrollbar_x = tb.Scrollbar(frame_tabla, orient=HORIZONTAL, command=tabla.xview)
    tabla.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
    
    scrollbar_y.pack(side=RIGHT, fill=Y)
    scrollbar_x.pack(side=BOTTOM, fill=X)
    tabla.pack(side=LEFT, fill=BOTH, expand=True)
    
    # Asignación de colores para las filas pares, impares y la etiqueta K
    tabla.tag_configure('k_row', background='#0d47a1', foreground='#ffffff') 
    tabla.tag_configure('oddrow', background='#2b3e50', foreground='#ffffff')
    tabla.tag_configure('evenrow', background='#34495e', foreground='#ffffff')

    # Vincula el botón de cálculo con la función procesar_calculo enviando todos los widgets necesarios
    tech_param = "1G" if "1G" in tecnologia_completa else "2G"
    btn_calc = tb.Button(frame_izq, text="Calcular Matriz y Resultados", bootstyle="success", 
                         command=lambda: procesar_calculo(tech_param, ancho_banda_var, entrada_radio, entrada_j, entrada_n, sectores_var, entrada_q, resultado_labels, mensaje_rp, tabla))
    btn_calc.grid(row=12, column=0, columnspan=2, pady=10, ipadx=20)

# Inicializa la ventana principal del planificador
def iniciar_app():
    app = tb.Window(themename="superhero")
    app.title("Planificador de Frecuencias")
    app.geometry("800x500")

    tb.Label(app, text="FACULTAD DE INGENIERÍA - UMSA\nETN1038", font=("Segoe UI", 14), justify="center", foreground="#b0bec5").pack(pady=15)
    tb.Label(app, text="PLANIFICADOR DE FRECUENCIAS PARA TELEFONÍA MÓVIL", font=("Segoe UI", 18, "bold"), foreground="#ffffff").pack(pady=15)

    frame_info = tb.Frame(app)
    frame_info.pack(pady=10)

    tb.Label(frame_info, text="Integrantes:\n- Ivan Alejandro Mendoza Mendoza\n- Mariela Paucara Choque\n- Santos Quispe Suri", font=("Segoe UI", 12), justify="center").pack(pady=5)
    tb.Label(frame_info, text="Telecommunications Engineering Lab", font=("Segoe UI", 12), justify="center").pack(pady=10)

    tb.Label(app, text="Seleccione la tecnología a analizar:", font=("Segoe UI", 12, "bold")).pack(pady=15)

    frame_botones = tb.Frame(app)
    frame_botones.pack()

    # Botones para abrir la calculadora en 1G o 2G
    tb.Button(frame_botones, text="1G (FDMA)", bootstyle="primary-outline", command=lambda: crear_ventana_configuracion("1G (FDMA)"), width=20).pack(side=LEFT, padx=15)
    tb.Button(frame_botones, text="2G (FDMA + TDMA)", bootstyle="info-outline", command=lambda: crear_ventana_configuracion("2G (FDMA + TDMA)"), width=20).pack(side=LEFT, padx=15)

    app.mainloop()