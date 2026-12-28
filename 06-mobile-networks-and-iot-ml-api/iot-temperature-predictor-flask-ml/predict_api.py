from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # Permitir peticiones desde el frontend

# Variable global para el modelo entrenado
modelo_rf = None
metricas_modelo = {}

# =============================================================================
# CONFIGURACIÓN DE BASE DE DATOS
# =============================================================================
DB_CONFIG = {
    'host': 'sql102.byetcluster.com',
    'user': 'if0_40451909',
    'password': os.getenv('DB_PASSWORD', ''),
    'database': 'if0_40451909_temp',
    'port': 3306
}

# =============================================================================
# FUNCIÓN: CARGAR DATOS DESDE LA API PHP EN LA NUBE (INFINITYFREE)
# =============================================================================
def cargar_datos_desde_bd():
    """Carga todos los datos históricos SOLO desde la API PHP (sin archivos locales)"""
    import requests
    import time
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    
    all_data = []
    
    try:
        print("🌐 Cargando datos desde InfinityFree (100% en la nube)...")
        
        # Configurar sesión con reintentos automáticos
        session = requests.Session()
        retry = Retry(
            total=5,
            backoff_factor=2,
            status_forcelist=[500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)
        
        # Headers para simular navegador
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Cache-Control': 'no-cache',
        })
        
        # Cargar datos por año en chunks pequeños (30 días por petición)
        years = [2022, 2023, 2024, 2025]
        
        for year in years:
            print(f"   📅 Año {year}...", end=' ', flush=True)
            year_data = []
            
            # Dividir el año en chunks de 30 días
            for inicio in range(1, 367, 30):
                fin = min(inicio + 29, 366)
                url = f"https://example-telemetry-api.local/buscar.php?anio={year}&inicio={inicio}&fin={fin}"
                
                max_attempts = 5
                for attempt in range(max_attempts):
                    try:
                        response = session.get(url, timeout=45)
                        
                        if response.status_code == 200:
                            try:
                                data = response.json()
                                if isinstance(data, list) and len(data) > 0:
                                    year_data.extend(data)
                                break  # Éxito
                            except ValueError:
                                print(f"\n      ⚠️ Respuesta no es JSON válido")
                                if attempt < max_attempts - 1:
                                    time.sleep(3)
                                    continue
                        else:
                            print(f"\n      ⚠️ Status {response.status_code}, reintentando...")
                            
                    except requests.exceptions.Timeout:
                        if attempt < max_attempts - 1:
                            wait_time = 3 * (attempt + 1)
                            print(f"\n      ⏱️ Timeout, esperando {wait_time}s...")
                            time.sleep(wait_time)
                        else:
                            print(f"\n      ❌ Timeout después de {max_attempts} intentos")
                            
                    except requests.exceptions.ConnectionError as e:
                        if attempt < max_attempts - 1:
                            wait_time = 3 * (attempt + 1)
                            print(f"\n      🔌 Error de conexión, esperando {wait_time}s...")
                            time.sleep(wait_time)
                        else:
                            print(f"\n      ❌ Error de conexión persistente")
                            
                    except Exception as e:
                        print(f"\n      ⚠️ Error inesperado: {str(e)[:50]}")
                        if attempt < max_attempts - 1:
                            time.sleep(3)
                
                # Pequeña pausa entre peticiones para no saturar
                time.sleep(1.5)
            
            if len(year_data) > 0:
                all_data.extend(year_data)
                print(f"✓ {len(year_data)} registros")
            else:
                print(f"⚠️ Sin datos")
        
        if len(all_data) == 0:
            print("\n❌ No se pudieron cargar datos desde la nube")
            print("💡 Verifica que https://example-telemetry-api.local/buscar.php esté funcionando")
            return None
        
        # Convertir a DataFrame
        df = pd.DataFrame(all_data)
        
        # Normalizar nombres de columnas
        if 'Dia del anio' in df.columns:
            df.rename(columns={'Dia del anio': 'Dia_del_anio'}, inplace=True)
        
        # Convertir tipos de datos
        df['Anio'] = pd.to_numeric(df['Anio'], errors='coerce')
        df['Dia_del_anio'] = pd.to_numeric(df['Dia_del_anio'], errors='coerce')
        df['Temperatura'] = pd.to_numeric(df['Temperatura'], errors='coerce')
        
        # Eliminar duplicados y valores nulos
        df = df.drop_duplicates()
        df = df.dropna()
        
        print(f"\n✅ Datos cargados desde la nube: {len(df)} registros")
        print(f"   Rango: {df['Anio'].min()}-{df['Anio'].max()}")
        
        return df
        
    except Exception as e:
        print(f"\n❌ Error fatal: {e}")
        import traceback
        traceback.print_exc()
        return None

# =============================================================================
# FUNCIÓN: ENTRENAR MODELO RANDOM FOREST
# =============================================================================
def entrenar_modelo():
    """Entrena el modelo Random Forest con los datos históricos"""
    global modelo_rf, metricas_modelo
    
    # Cargar datos
    df = cargar_datos_desde_bd()
    
    if df is None or len(df) == 0:
        print("❌ No hay datos para entrenar")
        return False
    
    # Preparar características (features)
    # Normalizar nombre de columna si es necesario
    dia_col = 'Dia_del_anio' if 'Dia_del_anio' in df.columns else 'Dia del anio'
    
    df['Mes'] = ((df[dia_col] - 1) // 30) + 1  # Aproximación de mes
    df['Dia_mes'] = ((df[dia_col] - 1) % 30) + 1  # Día del mes aproximado
    df['Trimestre'] = ((df['Mes'] - 1) // 3) + 1
    df['Es_verano'] = df[dia_col].apply(lambda x: 1 if 355 <= x or x <= 80 else 0)
    df['Es_invierno'] = df[dia_col].apply(lambda x: 1 if 172 <= x <= 264 else 0)
    
    # Características de entrada (X) y salida (y)
    X = df[['Anio', dia_col, 'Mes', 'Dia_mes', 'Trimestre', 'Es_verano', 'Es_invierno']]
    X.columns = ['Anio', 'Dia_del_anio', 'Mes', 'Dia_mes', 'Trimestre', 'Es_verano', 'Es_invierno']
    y = df['Temperatura']
    
    # Dividir en entrenamiento y prueba (80% - 20%)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Crear y entrenar el modelo Random Forest
    modelo_rf = RandomForestRegressor(
        n_estimators=100,      # Número de árboles
        max_depth=15,          # Profundidad máxima
        min_samples_split=5,   # Mínimo de muestras para dividir
        min_samples_leaf=2,    # Mínimo de muestras en hojas
        random_state=42
    )
    
    print("🌲 Entrenando Random Forest...")
    modelo_rf.fit(X_train, y_train)
    
    # Evaluar el modelo
    y_pred = modelo_rf.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    metricas_modelo = {
        'mse': float(mse),
        'rmse': float(rmse),
        'r2': float(r2),
        'registros_entrenamiento': len(X_train),
        'registros_prueba': len(X_test)
    }
    
    print(f"✅ Modelo entrenado exitosamente")
    print(f"   - RMSE: {rmse:.2f}°C")
    print(f"   - R² Score: {r2:.3f}")
    
    return True

# =============================================================================
# FUNCIÓN: CONVERTIR FECHA A CARACTERÍSTICAS
# =============================================================================
def fecha_a_features(dia, mes, anio):
    """Convierte una fecha en las características necesarias para el modelo"""
    # Calcular día del año
    fecha = datetime(anio, mes, dia)
    dia_del_anio = fecha.timetuple().tm_yday
    
    # Calcular características adicionales
    mes_calc = ((dia_del_anio - 1) // 30) + 1
    dia_mes = ((dia_del_anio - 1) % 30) + 1
    trimestre = ((mes_calc - 1) // 3) + 1
    es_verano = 1 if 355 <= dia_del_anio or dia_del_anio <= 80 else 0
    es_invierno = 1 if 172 <= dia_del_anio <= 264 else 0
    
    return [anio, dia_del_anio, mes_calc, dia_mes, trimestre, es_verano, es_invierno]

# =============================================================================
# ENDPOINT: INICIALIZAR/REENTRENAR MODELO
# =============================================================================
@app.route('/train', methods=['GET'])
def train():
    """Endpoint para entrenar o reentrenar el modelo"""
    exito = entrenar_modelo()
    
    if exito:
        return jsonify({
            'status': 'success',
            'mensaje': 'Modelo entrenado exitosamente',
            'metricas': metricas_modelo
        })
    else:
        return jsonify({
            'status': 'error',
            'mensaje': 'Error al entrenar el modelo'
        }), 500

# =============================================================================
# ENDPOINT: OBTENER MÉTRICAS DEL MODELO
# =============================================================================
@app.route('/metrics', methods=['GET'])
def metrics():
    """Devuelve las métricas del modelo actual"""
    if modelo_rf is None:
        return jsonify({
            'status': 'error',
            'mensaje': 'Modelo no entrenado'
        }), 400
    
    return jsonify({
        'status': 'success',
        'metricas': metricas_modelo
    })

# =============================================================================
# ENDPOINT: PREDECIR TEMPERATURA
# =============================================================================
@app.route('/predict', methods=['GET'])
def predict():
    """
    Endpoint principal para predicción
    Parámetros: fecha (formato: DD/MM/YYYY)
    Ejemplo: /predict?fecha=15/10/2025
    """
    try:
        # Verificar que el modelo esté entrenado
        if modelo_rf is None:
            return jsonify({
                'status': 'error',
                'mensaje': 'Modelo no entrenado. Llama primero a /train'
            }), 400
        
        # Obtener y validar parámetro de fecha
        fecha_str = request.args.get('fecha')
        if not fecha_str:
            return jsonify({
                'status': 'error',
                'mensaje': 'Parámetro "fecha" requerido (formato: DD/MM/YYYY)'
            }), 400
        
        # Parsear fecha
        try:
            dia, mes, anio = map(int, fecha_str.split('/'))
            
            # Validar fecha
            if not (1 <= dia <= 31 and 1 <= mes <= 12 and 2022 <= anio <= 2030):
                raise ValueError("Fecha fuera de rango válido")
                
        except ValueError as e:
            return jsonify({
                'status': 'error',
                'mensaje': f'Formato de fecha inválido: {str(e)}'
            }), 400
        
        # Convertir fecha a características
        features = fecha_a_features(dia, mes, anio)
        
        # Realizar predicción
        prediccion = modelo_rf.predict([features])[0]
        
        # Calcular intervalo de confianza (aproximado)
        std_dev = metricas_modelo.get('rmse', 1.0)
        intervalo_inferior = prediccion - 1.96 * std_dev
        intervalo_superior = prediccion + 1.96 * std_dev
        
        return jsonify({
            'status': 'success',
            'fecha': fecha_str,
            'prediccion': round(float(prediccion), 2),
            'intervalo_confianza': {
                'inferior': round(float(intervalo_inferior), 2),
                'superior': round(float(intervalo_superior), 2)
            },
            'unidad': '°C',
            'metricas_modelo': {
                'rmse': metricas_modelo.get('rmse'),
                'r2': metricas_modelo.get('r2')
            }
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'mensaje': f'Error en predicción: {str(e)}'
        }), 500

# =============================================================================
# ENDPOINT: ESTADO DEL SERVIDOR
# =============================================================================
@app.route('/health', methods=['GET'])
def health():
    """Endpoint para verificar el estado del servidor"""
    return jsonify({
        'status': 'ok',
        'modelo_entrenado': modelo_rf is not None,
        'timestamp': datetime.now().isoformat()
    })

# =============================================================================
# INICIALIZACIÓN
# =============================================================================
if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Iniciando servidor de predicción de temperatura")
    print("=" * 60)
    
    # Entrenar modelo al iniciar
    print("\n🌲 Entrenando modelo Random Forest...")
    entrenar_modelo()
    
    print("\n✅ Servidor listo")
    print("📡 Endpoints disponibles:")
    print("   - GET /predict?fecha=DD/MM/YYYY  → Predecir temperatura")
    print("   - GET /train                     → Reentrenar modelo")
    print("   - GET /metrics                   → Ver métricas")
    print("   - GET /health                    → Estado del servidor")
    print("=" * 60)
    print()
    
    # Iniciar servidor
    app.run(host='0.0.0.0', port=5000, debug=True)