import math as ma

# Verifica si el valor J es un número rómbico válido
def es_numero_rombico(j):
    numeros_rombicos = [1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 27, 28, 37, 48]
    return int(j) in numeros_rombicos

# Realiza todos los cálculos físicos y de capacidad de la red celular
def calcular_parametros_red(tecnologia, ancho_banda_mhz, radio, j, n, sectores, q):
    if radio <= 0 or q <= 0:
        raise ValueError("El radio y Q deben ser valores positivos mayores a cero.")
    if n < 2.7 or n > 5:
        raise ValueError("El valor de n debe estar entre 2.7 y 5.")
    if not es_numero_rombico(j):
        raise ValueError("El valor de J debe ser un número rómbico válido.")

    # Calcula el número de subportadoras dependiendo de la tecnología
    if tecnologia == "1G":
        nro_subportadoras = int((ancho_banda_mhz * 1000) / 30)
    elif tecnologia == "2G":
        nro_subportadoras = int((ancho_banda_mhz * 1000) / 200) - 1
    else:
        raise ValueError("Tecnología no soportada.")

    # Distancia de reutilización
    D = radio * (3 * j) ** 0.5

    # Área del cluster y área total de cobertura
    if j == 1 and q == 1:
        Sr = ma.pi * radio ** 2
    else:
        Sr = j * radio ** 2 * 3 * (3 ** 0.5) / 2
    
    area_total = Sr * q

    # Relación de protección según la sectorización
    if sectores == 1:
        rp = (1 / 6) * ((D / radio) - 1) ** n 
    elif sectores == 3:
        rp = (1 / 3) * ((D / radio) - 1) ** n
    else:
        raise ValueError("Número de sectores inválido.")

    # Conversión a decibelios y cálculo de frecuencias
    rpf = 10 * ma.log10(rp) if rp > 0 else 0
    freq_celda = ma.floor(nro_subportadoras / j)  
    freq_sector = ma.floor(freq_celda / sectores)  

    # Cálculo de canales según la tecnología
    if tecnologia == "1G":
        canal_sector = freq_sector * 1  
    elif tecnologia == "2G":
        canal_sector = freq_sector * 8  

    canal_celda = canal_sector * sectores  
    canal_cluster = canal_celda * j  
    canal_total = canal_cluster * q  

    # Determina si la red cumple con los parámetros óptimos
    es_viable = 8 <= rpf <= 12
    if es_viable:
        mensaje_rp = "✓ Red viable (rp óptimo)"
    elif rpf < 8:
        mensaje_rp = "Red no viable: rp menor a 8 dB"
    else:
        mensaje_rp = "Red no viable: rp mayor a 12 dB"

    # Retorna un diccionario con todos los resultados listos para mostrar
    return {
        "nro_subportadoras": nro_subportadoras,
        "D": D,
        "Sr": Sr,
        "area_total": area_total,
        "rpf": rpf,
        "freq_sector": freq_sector,
        "canal_sector": canal_sector,
        "canal_celda": canal_celda,
        "canal_cluster": canal_cluster,
        "canal_total": canal_total,
        "es_viable": es_viable,
        "mensaje_viabilidad": mensaje_rp
    }

# Genera los arreglos de datos necesarios para construir la tabla visual
def generar_matriz_frecuencias(nro_subportadoras, j, sectores):
    abc = ['A', 'B', 'C']
    m = 1
    cols = sectores * int(j)
    
    cabeceras = []
    fila_k = []

    # Construye las cabeceras (Ej: 1(A)) y la subcabecera k
    for i in range(sectores):
        for k in range(1, int(j) + 1):
            cabeceras.append(f"{k}({abc[i]})")
            fila_k.append(f"k={m}")
            m += 1

    # Rellena las celdas con el número de portadora o un guion si sobra espacio
    filas_datos = []
    rows_data = ma.ceil(nro_subportadoras / cols)
    num = 1
    for i in range(rows_data):  
        fila = []
        for k in range(cols):
            if num <= nro_subportadoras:
                fila.append(str(num))
            else:
                fila.append('-')
            num += 1
        filas_datos.append(fila)

    return cabeceras, fila_k, filas_datos