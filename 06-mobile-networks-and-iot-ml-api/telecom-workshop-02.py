import customtkinter as ctk
import math
import tkinter as tk
from tkinter import ttk, messagebox
# CONFIGURACIÓN INICIAL DE LA INTERFAZ
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
class FrequencyPlanner(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración de la ventana principal
        self.title("📡 Planificador de Frecuencias - Telefonía Móvil")
        self.geometry("1400x900")
        self.minsize(1300, 800)

        # para la columna 0 se expandirá
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Crear todos los widgets de la interfaz
        self.create_widgets()

    def create_widgets(self):
        #  esquinas redondeadas y color de fondo personalizado
        main = ctk.CTkFrame(self, corner_radius=16, fg_color="#1b1f2a")
        main.grid(row=0, column=0, padx=16, pady=16, sticky="nsew")
        main.grid_columnconfigure(1, weight=1)  # La columna 1 (derecha) se expande
        main.grid_rowconfigure(0, weight=1)     # La fila 0 se expande
        # ====== PANEL IZQUIERDO (PARÁMETROS DE ENTRADA) ======
        # para los controles de entrada con ancho fijo
        left = ctk.CTkFrame(main, width=360, corner_radius=16, fg_color="#23283b")
        left.grid(row=0, column=0, padx=10, pady=10, sticky="nsw")
        left.grid_propagate(False)  # Evita que cambie de tamaño

        # Variables para almacenar los valores de entrada del usuario
        self.tech_var = ctk.StringVar(value="1G")       # Tecnología (1G o 2G)
        self.radius_var = ctk.StringVar()               # Radio de cobertura [km]
        self.j_var = ctk.StringVar()                    # Valor de cluster J (rómbico)
        self.bw_var = ctk.StringVar(value="5")          # Ancho de banda [MHz]
        self.n_var = ctk.StringVar()                    # Exponente de path loss (2.7-5)
        self.sector_var = ctk.StringVar(value="1")      # Sectores por celda (1 o 3)
        self.q_var = ctk.StringVar(value="1")           # Índice de reutilización Q
        self.subportadora_var = ctk.StringVar(value="30") # Ancho subportadora [kHz]

        # Título del panel de parámetros
        ctk.CTkLabel(left, text=" Parámetros de Entrada",
                     font=("Arial Black", 16),
                     text_color="#7df9ff").pack(pady=12)

        # Función auxiliar para crear etiquetas y campos de entrada 
        def add(label, var, readonly=False):
            """Crea una etiqueta y un campo de entrada con el estilo consistente"""
            ctk.CTkLabel(left, text=label, font=("Arial", 13)).pack(anchor="w", pady=(6, 2))
            state = "readonly" if readonly else "normal"
            ctk.CTkEntry(left, textvariable=var, height=32, width=320,
                         corner_radius=10, state=state).pack(pady=2)

        # los parámetros de entrada
        add("Radio de cobertura (km):", self.radius_var)        # R - Radio de la celda
        add("Valor de J (cluster):", self.j_var)                # J - Número rómbico
        add("Valor de n (2.7 - 5):", self.n_var)                # n - Exponente path loss
        add("Índice de reutilización Q:", self.q_var)           # Q - Número de clusters

        # Selector de tecnología (1G o 2G)
        ctk.CTkLabel(left, text="Tecnología:", font=("Arial", 13)).pack(anchor="w", pady=(8, 2))
        ctk.CTkSegmentedButton(left, values=["1G", "2G"],
                               variable=self.tech_var,
                               command=self.update_ui,  # Actualiza UI al cambiar
                               height=32).pack(pady=4)

        # Selector de ancho de banda (depende de la tecnología)
        ctk.CTkLabel(left, text="Ancho de banda (MHz):", font=("Arial", 13)).pack(anchor="w", pady=(8, 2))
        self.bw_menu = ctk.CTkOptionMenu(left, variable=self.bw_var, values=["5", "10"],
                                         height=32, corner_radius=10)
        self.bw_menu.pack(pady=2)

        # Ancho de subportadora (calculado automáticamente según tecnología)
        ctk.CTkLabel(left, text="Ancho de subportadora (kHz):", font=("Arial", 13)).pack(anchor="w", pady=(8, 2))
        ctk.CTkEntry(left, textvariable=self.subportadora_var,
                     state="readonly", height=32, width=320,
                     corner_radius=10).pack(pady=2)

        # Selector de sectores por celda (1 = omnidireccional, 3 = sectorizado)
        ctk.CTkLabel(left, text="Sectores por celda:", font=("Arial", 13)).pack(anchor="w", pady=(8, 2))
        ctk.CTkSegmentedButton(left, values=["1", "3"], variable=self.sector_var, height=32).pack(pady=4)

        # Botón para ejecutar los cálculos
        ctk.CTkButton(left, text=" Calcular",
                      command=self.calculate,  # Función que realiza todos los cálculos
                      height=42, width=320,
                      fg_color="#00c853",      # Verde
                      hover_color="#00a046",   # Verde oscuro al pasar mouse
                      corner_radius=12).pack(pady=14)

        # ====== PANEL DERECHO (RESULTADOS Y TABLA) ======
        right = ctk.CTkFrame(main, corner_radius=16, fg_color="#1f2333")
        right.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        right.grid_columnconfigure(0, weight=1)    # La columna 0 se expande
        right.grid_rowconfigure(1, weight=1)       # La fila 1 (tabla) se expande

        # ====== SECCIÓN DE RESULTADOS NUMÉRICOS ======
        # Frame con borde azul para resultados
        results_frame = ctk.CTkFrame(
            right,
            corner_radius=16,
            fg_color="#203a66",           # Azul oscuro
            border_width=3,
            border_color="#00e5ff"        # Azul claro para el borde
        )
        results_frame.grid(row=0, column=0, padx=8, pady=(12, 8), sticky="nsew")
        results_frame.grid_columnconfigure(0, weight=1)
        results_frame.grid_rowconfigure(0, weight=1)

        # Cabecera de resultados 
        header = ctk.CTkLabel(
            results_frame,
            text=" RESULTADOS DEL PLANIFICADOR",
            font=("Arial Black", 18),
            text_color="#ffe066"          # Amarillo
        )
        header.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 0))

        # Área de texto para mostrar resultados 
        self.result_text = tk.Text(
            results_frame,
            height=10,
            font=("Consolas", 15, "bold"),
            bg="#0f172a",           # Fondo azul muy oscuro
            fg="#e6f1ff",           # Texto blanco azulado
            insertbackground="white",
            relief="solid",
            bd=2
        )
        self.result_text.grid(row=1, column=0, padx=12, pady=12, sticky="nsew")

        # ====== TABLA DE DISTRIBUCIÓN DE FRECUENCIAS ======
        table_frame = ctk.CTkFrame(right, corner_radius=14, fg_color="#262b40")
        table_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Configurar estilo moderno para la tabla
        style = ttk.Style()
        try:
            style.theme_use("clam")  # Tema que permite más personalización
        except tk.TclError:
            pass

        # Estilo para las filas de la tabla
        style.configure("Treeview",
                        background="#1f2436",
                        foreground="white",
                        rowheight=30,
                        fieldbackground="#1f2436",
                        bordercolor="#00acc1",
                        relief="flat",
                        font=("Arial", 11))
        style.map("Treeview",
                  background=[("selected", "#00b894")],  # Verde cuando se selecciona
                  foreground=[("selected", "black")])

        # Estilo para los encabezados de la tabla
        style.configure("Treeview.Heading",
                        font=("Arial Black", 12),
                        background="#1565c0",      # Azul para encabezados
                        foreground="white",
                        bordercolor="#00e5ff",
                        relief="flat")
        style.map("Treeview.Heading",
                  background=[("active", "#1976d2")])  # Azul más claro al activar

        # Crear la tabla Treeview
        self.tree = ttk.Treeview(table_frame, show="headings")
        
        # Scrollbars para la tabla
        self.scroll_y = ctk.CTkScrollbar(table_frame, orientation="vertical", command=self.tree.yview)
        self.scroll_x = ctk.CTkScrollbar(table_frame, orientation="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.scroll_y.set, xscrollcommand=self.scroll_x.set)

        # Posicionar elementos en el grid
        self.tree.grid(row=0, column=0, sticky="nsew")
        self.scroll_y.grid(row=0, column=1, sticky="ns")
        self.scroll_x.grid(row=1, column=0, sticky="ew")

        # Configurar colores alternados para filas (efecto zebra)
        self.tree.tag_configure("oddrow", background="#242a40")    # Fila impar
        self.tree.tag_configure("evenrow", background="#29304a")   # Fila par

        # Configurar etiquetas de color para el área de resultados
        self._config_result_tags()

    def _config_result_tags(self):
        """
        Configura los estilos de texto para el área de resultados
        Permite mostrar diferentes tipos de información con colores distintivos
        """
        self.result_text.tag_config("titulo", foreground="#ffd54f", font=("Arial Black", 17, "underline"))
        self.result_text.tag_config("ok", foreground="#7CFC00", font=("Consolas", 15, "bold"))        # Verde - valores correctos
        self.result_text.tag_config("warning", foreground="#ff5252", font=("Consolas", 15, "bold"))   # Rojo - advertencias
        self.result_text.tag_config("cian", foreground="#00e5ff", font=("Consolas", 15))              # Cian - valores importantes
        self.result_text.tag_config("amarillo", foreground="#ffeb3b", font=("Consolas", 15))          # Amarillo - valores intermedios
        self.result_text.tag_config("blanco", foreground="#e6f1ff", font=("Consolas", 15))            # Blanco - texto normal
        self.result_text.tag_config("info", foreground="#80cbc4", font=("Consolas", 15))              # Verde azulado - información

    def update_ui(self, tech):
        """
        Actualiza la interfaz según la tecnología seleccionada
        1G:  con 30 kHz por subportadora
        2G:  con 200 kHz por subportadora
        """
        if tech == "1G":
            self.bw_menu.configure(values=["5", "10"])      # 1G solo permite 5 o 10 MHz
            self.bw_var.set("5")
            self.subportadora_var.set("30")                 # 30 kHz para 1G (FDMA)
        else:
            self.bw_menu.configure(values=["10", "15", "25"])  # 2G permite 10, 15 o 25 MHz
            self.bw_var.set("10")
            self.subportadora_var.set("200")                # 200 kHz para 2G (GSM)

    def calculate(self):
        """
        Realiza todos los cálculos basados en las fórmulas de planificación celular
        """
        try:
            # OBTENER Y VALIDAR PARÁMETROS DE ENTRADA
            tech = self.tech_var.get()                      # Tecnología (1G o 2G)
            R = float(self.radius_var.get())                # Radio de celda [km] - R
            J = int(self.j_var.get())                       # Número rómbico del cluster - J
            BW = float(self.bw_var.get()) * 1000            # Ancho de banda total [kHz]
            n = float(self.n_var.get())                     # Exponente de path loss (2.7-5) - n
            k = int(self.sector_var.get())                  # Sectores por celda (1 o 3) - k
            Q = int(self.q_var.get())                       # Índice de reutilización - Q

            # Validaciones de entrada 
            errors = []
            if not (2.7 <= n <= 5):
                errors.append("n debe estar entre 2.7 y 5")                 # Validación de n
            if k not in [1, 3]:
                errors.append("Sectores debe ser 1 o 3")                    # Validación de sectores
            if not self.es_rombico(J):
                errors.append("J debe ser un número rómbico válido")        # Validación de J
            if R <= 0 or R > 20:
                errors.append("Radio debe estar entre 0.02 y 20 km")        # Validación de radio
            if Q < 1:
                errors.append("Q debe ser >= 1")                            # Validación de Q

            # Mostrar errores si existen
            if errors:
                messagebox.showerror("❌ Errores de entrada", "\n".join(errors))
                return

            # CÁLCULOS PRINCIPALES - FÓRMULAS DE PLANIFICACIÓN CELULAR         
            # 1. NÚMERO DE SUBPORTADORAS (FÓRMULA: N_sub = BW_total / BW_subportadora)
            sub_bw = 30 if tech == "1G" else 200  # kHz - Ancho de subportadora según tecnología
            num_sub = int(BW // sub_bw)           # División entera para obtener número de subportadoras
            
            # Para 2G, se resta 1 canal para protección (según especificaciones)
            if tech == "2G":
                num_sub -= 1

            # 2. DISTANCIA DE REUTILIZACIÓN (FÓRMULA: D = R * √(3J))
            # Esta fórmula calcula la distancia mínima entre celdas que usan las mismas frecuencias
            # para evitar interferencia co-canal
            D = R * math.sqrt(3 * J)

            # 3. ÁREA DEL CLUSTER (FÓRMULA: S_c = (3√3/2) * R² * J)
            # -----------------------------------------------------------------------------
            # Calcula el área cubierta por un cluster de celdas hexagonales
            # (3√3/2) es el factor de área para hexágonos
            Sr = (3 * math.sqrt(3) / 2) * J * R ** 2

            # 4. ÁREA TOTAL CUBIERTA (FÓRMULA: S_total = S_c * Q)
            # -----------------------------------------------------------------------------
            # Calcula el área total cubierta por todos los clusters
            area_total = Sr * Q
            
            # Caso especial: si hay solo 1 celda y 1 cluster, usar área circular
            if J == 1 and Q == 1:
                area_total = math.pi * R ** 2  # Área circular
                Sr = math.pi * R ** 2

            # 5. RELACIÓN DE PROTECCIÓN C/I (FÓRMULA: C/I = 10*log10[(1/k)*((D/R)-1)^n])
            # -----------------------------------------------------------------------------
            # Calcula la relación señal-interferencia (C/I) en dB
            # k = 6 para sectores omnidireccionales, k = 3 para sectorizados
            # n = exponente de pérdida de trayectoria (2.7-5)
            if Q != 1:
                k_factor = 6 if k == 1 else 3  # Factor k según tipo de sectorización
                rp = 10 * math.log10((1 / k_factor) * ((D / R) - 1) ** n)
            else:
                rp = 0  # No hay reutilización, por lo tanto no hay interferencia

            # 6. DISTRIBUCIÓN DE FRECUENCIAS Y CANALES
            # -----------------------------------------------------------------------------
            freq_celda = num_sub // J  # Frecuencias por celda = Total subportadoras / J
            freq_sector = freq_celda // k  # Frecuencias por sector = Frecuencias celda / k
            
            # Canales por frecuencia 
            canales_por_frecuencia = 1 if tech == "1G" else 8
            
            # Cálculo de canales en diferentes niveles
            canal_sector = freq_sector * canales_por_frecuencia    # Canales por sector
            canal_celda = canal_sector * k                         # Canales por celda
            canal_cluster = canal_celda * J                        # Canales por cluster
            canal_total = canal_cluster * Q                        # Canales por área de servicio

            # CONSTRUIR TABLA DE DISTRIBUCIÓN DE FRECUENCIAS

            self.tree.delete(*self.tree.get_children())
            for col in self.tree["columns"]:
                self.tree.heading(col, text="")

            # Configurar columnas según J (cluster) y k (sectores)
            cols = J * k
            self.tree["columns"] = [f"c{i}" for i in range(cols)]

            # Ancho dinámico de columnas basado en el espacio disponible
            available_width = self.tree.winfo_width() or 1000
            col_width = max(90, available_width // max(cols, 1))
            
            # Configurar cada columna
            for i in range(cols):
                self.tree.column(f"c{i}", width=col_width, minwidth=90, anchor="center", stretch=False)
                self.tree.heading(f"c{i}", text=f"Sector {i+1}")

            # Generar datos para la tabla (formato similar al ejemplo del PDF)
            letra = 'A'  # Letra para identificar sectores (A, B, C)
            valor = 1    # Valor para identificar celdas (1, 2, 3...)
            rows = min(50, int(num_sub // (J * k)) + 3)  # Número de filas (máximo 50)
            
            for r in range(rows):
                fila = []
                for c in range(cols):
                    if r == 0:
                        # Primera fila: Identificadores de celda y sector (1A, 2A, 3A, 1B, 2B, etc.)
                        fila.append(f"{valor}{letra}")
                        valor += 1
                        if valor > J:
                            valor = 1
                            letra = chr(ord(letra) + 1)  # Cambiar letra después de J celdas
                    elif r == 1:
                        # Segunda fila: Identificadores de sector (k=1, k=2, etc.)
                        fila.append(f"k={c+1}")
                    else:
                        # Filas restantes: Frecuencias (f1, f2, f3, etc.)
                        idx = (r - 2) * cols + c + 1
                        fila.append(str(idx) if idx <= num_sub else "")
                
                # Alternar colores de fila para mejor legibilidad (efecto zebra)
                tag = "evenrow" if (r % 2 == 0) else "oddrow"
                self.tree.insert("", "end", values=fila, tags=(tag,))

            # MOSTRAR RESULTADOS EN EL ÁREA DE TEXTO

            self.result_text.delete("1.0", "end")  # Limpiar resultados anteriores
            self.result_text.insert("end", " RESULTADOS\n\n", ("titulo",))

            # a) Validación de J (número rómbico)
            self.result_text.insert("end", f"a) J válido: {' Sí' if self.es_rombico(J) else '❌ No'}\n", ("blanco",))
            
            # b) Número de subportadoras
            self.result_text.insert("end", f"b) Subportadoras: {num_sub}\n", ("cian",))
            
            # c) Distancia de reutilización (D)
            self.result_text.insert("end", f"c) Distancia de reutilización D: {D:.2f} km\n", ("amarillo",))
            
            # d) Área del cluster (S_c)
            self.result_text.insert("end", f"d) Área del cluster (Sr): {Sr:.2f} km²\n", ("amarillo",))
            
            # e) Área total de servicio
            self.result_text.insert("end", f"e) Área total de servicio: {area_total:.2f} km²\n", ("amarillo",))
            
            # f) Relación de protección (C/I)
            self.result_text.insert("end", f"f) Relación de protección (rp): {rp:.2f} dB\n", ("blanco",))

            # Advertencias sobre relación de protección (debe estar entre 8-12 dB)
            if rp < 8:
                self.result_text.insert("end", "⚠️ Advertencia: red no viable (rp < 8 dB)\n", ("warning",))
            elif rp > 12:
                self.result_text.insert("end", "⚠️ Advertencia: rp > 12 dB\n", ("warning",))
            else:
                self.result_text.insert("end", "✅ rp dentro del rango permitido (8 - 12 dB)\n", ("ok",))

            # g) Frecuencias por sector
            self.result_text.insert("end", f"\n\u2022 Frecuencias por sector: {freq_sector}\n", ("cian",))
            
            # h) Canales asignados en diferentes niveles
            self.result_text.insert("end", "h) Canales asignados:\n", ("titulo",))
            self.result_text.insert("end", f"   • Por sector: {canal_sector}\n", ("ok",))
            self.result_text.insert("end", f"   • Por celda: {canal_celda}\n", ("ok",))
            self.result_text.insert("end", f"   • Por cluster: {canal_cluster}\n", ("ok",))
            self.result_text.insert("end", f"   • Por área de servicio: {canal_total}\n", ("ok",))

        except ValueError:
            # Manejar errores de valores no numéricos
            messagebox.showerror("Error", "Ingresa valores numéricos válidos.")

    def es_rombico(self, J):
        """
        Verifica si J es un número rómbico válido según la fórmula:
        J = i² + j² + i*j donde i,j son enteros no negativos
        """
        if J < 1:
            return False
        for i in range(int(math.sqrt(J)) + 1):
            for j in range(int(math.sqrt(J)) + 1):
                if i*i + j*j + i*j == J:
                    return True
        return False

# Punto de entrada de la aplicación
if __name__ == "__main__":
    app = FrequencyPlanner()
    app.mainloop()