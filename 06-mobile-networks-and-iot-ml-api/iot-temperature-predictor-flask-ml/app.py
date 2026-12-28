from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from datetime import datetime
import pickle
import os
import requests
import warnings
warnings.filterwarnings('ignore')

# Crear la aplicación Flask
app = Flask(__name__)
CORS(app)  # Permite comunicación con tu frontend

class PredictorTemperatura:
    def __init__(self):
        self.modelo = None
        self.datos_entrenados = False
        self.df = None
        self.ultimo_entrenamiento = None
    
    def cargar_datos_desde_tu_api(self):
        """Carga datos desde TU API de InfinityFree: example-telemetry-api.local"""
        try:
            print("📥 CARGANDO DATOS DESDE TU API...")
            print("🔗 URL: https://example-telemetry-api.local/buscar.php")
            
            # Lista de años disponibles en tu API
            años = [2022, 2023, 2024]
            todos_datos = []
            
            for año in años:
                print(f"📊 Obteniendo datos del año {año}...")
                
                # URL EXACTA de tu API
                api_url = f"https://example-telemetry-api.local/buscar.php?anio={año}&inicio=1&fin=365"
                print(f"   🔍 Consultando: {api_url}")
                
                response = requests.get(api_url, timeout=30)
                
                if response.status_code == 200:
                    datos_año = response.json()
                    print(f"   ✅ Año {año}: {len(datos_año)} registros obtenidos")
                    
                    # Verificar estructura de los datos
                    if len(datos_año) > 0:
                        print(f"   📝 Ejemplo de registro: {datos_año[0]}")
                        todos_datos.extend(datos_año)
                    else:
                        print(f"   ⚠️  Año {año}: Sin datos")
                else:
                    print(f"   ❌ Error {año}: Código {response.status_code}")
            
            if not todos_datos:
                print("❌ CRÍTICO: No se pudieron cargar datos de ningún año")
                return False
            
            # CONVERTIR A DATAFRAME
            self.df = pd.DataFrame(todos_datos)
            print(f"📈 DataFrame creado con {len(self.df)} registros")
            print(f"📋 Columnas disponibles: {list(self.df.columns)}")
            
            # VERIFICAR Y RENOMBRAR COLUMNAS
            mapeo_columnas = {}
            if 'Anio' in self.df.columns:
                mapeo_columnas['Anio'] = 'año'
            if 'Dia del anio' in self.df.columns:
                mapeo_columnas['Dia del anio'] = 'dia_anio'
            if 'Temperatura' in self.df.columns:
                mapeo_columnas['Temperatura'] = 'temperatura'
            
            self.df = self.df.rename(columns=mapeo_columnas)
            print(f"📝 Columnas renombradas: {list(self.df.columns)}")
            
            # VERIFICAR QUE TENEMOS LAS COLUMNAS NECESARIAS
            columnas_requeridas = ['año', 'dia_anio', 'temperatura']
            for col in columnas_requeridas:
                if col not in self.df.columns:
                    print(f"❌ COLUMNA FALTANTE: {col}")
                    return False
            
            # CONVERTIR TIPOS DE DATOS
            self.df['año'] = self.df['año'].astype(int)
            self.df['dia_anio'] = self.df['dia_anio'].astype(int)
            self.df['temperatura'] = self.df['temperatura'].astype(float)
            
            # CREAR FECHA COMPLETA
            self.df['fecha'] = self.df.apply(
                lambda x: datetime(x['año'], 1, 1) + pd.Timedelta(days=x['dia_anio']-1), 
                axis=1
            )
            
            # EXTRAER CARACTERÍSTICAS TEMPORALES
            self.df['dia'] = self.df['fecha'].dt.day
            self.df['mes'] = self.df['fecha'].dt.month
            self.df['dia_semana'] = self.df['fecha'].dt.dayofweek
            self.df['semana_año'] = self.df['fecha'].dt.isocalendar().week
            
            # LIMPIAR DATOS
            registros_antes = len(self.df)
            self.df = self.df.dropna()
            registros_despues = len(self.df)
            
            print(f"🧹 Datos limpiados: {registros_antes} → {registros_despues} registros")
            print(f"📅 Rango de fechas: {self.df['fecha'].min()} a {self.df['fecha'].max()}")
            print(f"🌡️  Rango de temperaturas: {self.df['temperatura'].min():.1f}°C a {self.df['temperatura'].max():.1f}°C")
            
            return True
                
        except Exception as e:
            print(f"❌ ERROR CARGANDO DATOS: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def entrenar_modelo(self):
        """Entrena el modelo Random Forest con tus datos"""
        try:
            if self.df is None or len(self.df) < 10:
                print("❌ Datos insuficientes para entrenar")
                return False
            
            print("🎯 INICIANDO ENTRENAMIENTO DEL MODELO...")
            
            # DEFINIR CARACTERÍSTICAS PARA EL MODELO
            caracteristicas = ['dia_anio', 'mes', 'dia', 'dia_semana', 'semana_año', 'año']
            print(f"📊 Características usadas: {caracteristicas}")
            
            X = self.df[caracteristicas]
            y = self.df['temperatura']
            
            print(f"📈 Conjunto de datos: {len(X)} registros")
            print(f"🌡️  Temperatura promedio: {y.mean():.2f}°C")
            
            # DIVIDIR DATOS (80% entrenamiento, 20% prueba)
            X_ent, X_prueba, y_ent, y_prueba = train_test_split(
                X, y, test_size=0.2, random_state=42, shuffle=True
            )
            
            print(f"   🎯 Entrenamiento: {len(X_ent)} registros")
            print(f"   🧪 Prueba: {len(X_prueba)} registros")
            
            # CREAR MODELO RANDOM FOREST
            self.modelo = RandomForestRegressor(
                n_estimators=150,      # 150 árboles para mejor precisión
                max_depth=20,          # Mayor profundidad
                min_samples_split=3,   # Menos muestras para dividir
                min_samples_leaf=1,    # Menos muestras en hoja
                random_state=42,       # Resultados reproducibles
                n_jobs=-1              # Usar todos los cores del CPU
            )
            
            print("🌳 ENTRENANDO ÁRBOLES DE DECISIÓN...")
            self.modelo.fit(X_ent, y_ent)
            
            # EVALUAR EL MODELO
            print("📊 EVALUANDO PRECISIÓN DEL MODELO...")
            predicciones = self.modelo.predict(X_prueba)
            mae = mean_absolute_error(y_prueba, predicciones)
            
            # CALCULAR MÉTRICAS ADICIONALES
            rango_temperaturas = y_prueba.max() - y_prueba.min()
            precision_porcentaje = max(0, 100 * (1 - mae / rango_temperaturas))
            
            # PRECISIÓN POR AÑO
            resultados_por_año = {}
            for año in self.df['año'].unique():
                datos_año = self.df[self.df['año'] == año]
                if len(datos_año) > 0:
                    temp_promedio = datos_año['temperatura'].mean()
                    resultados_por_año[año] = temp_promedio
            
            print("✅ MODELO ENTRENADO EXITOSAMENTE!")
            print("📈 MÉTRICAS FINALES:")
            print(f"   • Error Absoluto Medio: {mae:.2f}°C")
            print(f"   • Precisión: {precision_porcentaje:.1f}%")
            print(f"   • Árboles en el bosque: {len(self.modelo.estimators_)}")
            print(f"   • Temperaturas por año: {resultados_por_año}")
            
            self.datos_entrenados = True
            self.ultimo_entrenamiento = datetime.now()
            return True
            
        except Exception as e:
            print(f"❌ ERROR ENTRENANDO MODELO: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def predecir_temperatura(self, fecha_str):
        """Predice temperatura para una fecha específica"""
        if not self.datos_entrenados or self.modelo is None:
            return {"error": "Modelo no entrenado. Primero ejecuta el entrenamiento."}
        
        try:
            print(f"🔮 SOLICITANDO PREDICCIÓN PARA: {fecha_str}")
            
            # CONVERTIR FECHA STRING A DATETIME
            fecha = datetime.strptime(fecha_str, '%d/%m/%Y')
            
            # CALCULAR CARACTERÍSTICAS
            dia_anio = fecha.timetuple().tm_yday
            mes = fecha.month
            dia = fecha.day
            dia_semana = fecha.weekday()
            semana_año = fecha.isocalendar()[1]
            año = fecha.year
            
            print(f"📋 Características calculadas:")
            print(f"   • Día del año: {dia_anio}")
            print(f"   • Mes: {mes}")
            print(f"   • Día: {dia}") 
            print(f"   • Año: {año}")
            
            # PREPARAR DATOS PARA PREDICCIÓN
            caracteristicas = [[dia_anio, mes, dia, dia_semana, semana_año, año]]
            
            # REALIZAR PREDICCIÓN PRINCIPAL
            prediccion_principal = self.modelo.predict(caracteristicas)[0]
            
            # CALCULAR INTERVALO DE CONFIANZA (usando todos los árboles)
            predicciones_arboles = []
            for arbol in self.modelo.estimators_:
                pred_arbol = arbol.predict(caracteristicas)[0]
                predicciones_arboles.append(pred_arbol)
            
            std_prediccion = np.std(predicciones_arboles)
            margen_error = std_prediccion * 1.96  # 95% intervalo de confianza
            
            # ENCONTRAR DATOS HISTÓRICOS SIMILARES
            datos_similares = self.df[
                (self.df['mes'] == mes) & 
                (abs(self.df['dia'] - dia) <= 5)
            ]
            
            temp_historica_similar = None
            if len(datos_similares) > 0:
                temp_historica_similar = datos_similares['temperatura'].mean()
            
            print(f"📊 Resultados de predicción:")
            print(f"   • Temperatura predicha: {prediccion_principal:.2f}°C")
            print(f"   • Margen de error: ±{margen_error:.2f}°C")
            print(f"   • Temperatura histórica similar: {temp_historica_similar:.2f}°C" if temp_historica_similar else "   • Sin datos históricos similares")
            
            # PREPARAR RESPUESTA
            resultado = {
                'fecha': fecha_str,
                'temperatura_predicha': round(prediccion_principal, 2),
                'intervalo_confianza': round(std_prediccion, 2),
                'rango_min': round(prediccion_principal - margen_error, 2),
                'rango_max': round(prediccion_principal + margen_error, 2),
                'año': año,
                'dia_anio': dia_anio,
                'mes': mes,
                'modelo': 'Random Forest (150 árboles)',
                'precision': f"±{margen_error:.2f}°C (95% confianza)",
                'datos_entrenamiento': len(self.df),
                'ultimo_entrenamiento': self.ultimo_entrenamiento.strftime('%d/%m/%Y %H:%M') if self.ultimo_entrenamiento else None
            }
            
            if temp_historica_similar:
                resultado['temperatura_historica_similar'] = round(temp_historica_similar, 2)
            
            return resultado
            
        except Exception as e:
            error_msg = f"Error en predicción: {str(e)}"
            print(f"❌ {error_msg}")
            return {"error": error_msg}
    
    def guardar_modelo(self, archivo='modelo_rf.pkl'):
        """Guarda el modelo entrenado en disco"""
        if self.modelo is not None:
            with open(archivo, 'wb') as f:
                pickle.dump({
                    'modelo': self.modelo,
                    'fecha_entrenamiento': self.ultimo_entrenamiento,
                    'registros_entrenamiento': len(self.df) if self.df is not None else 0
                }, f)
            print(f"💾 Modelo guardado como: {archivo}")
    
    def cargar_modelo(self, archivo='modelo_rf.pkl'):
        """Carga un modelo previamente entrenado"""
        try:
            if os.path.exists(archivo):
                with open(archivo, 'rb') as f:
                    datos_modelo = pickle.load(f)
                
                self.modelo = datos_modelo['modelo']
                self.ultimo_entrenamiento = datos_modelo['fecha_entrenamiento']
                self.datos_entrenados = True
                
                print(f"📂 Modelo cargado desde: {archivo}")
                print(f"📅 Entrenado el: {self.ultimo_entrenamiento}")
                print(f"📊 Con: {datos_modelo['registros_entrenamiento']} registros")
                return True
            else:
                print("ℹ️ No se encontró modelo pre-entrenado")
                return False
                
        except Exception as e:
            print(f"❌ Error cargando modelo: {e}")
            return False

# ================= INSTANCIA GLOBAL =================
predictor = PredictorTemperatura()

# ================= RUTAS DE LA API =================

@app.route('/')
def home():
    return jsonify({
        "mensaje": "API de Predicción de Temperatura Bolivia - Random Forest",
        "desarrollado_por": "ETN-1038 Tecnologías de Telecomunicaciones",
        "api_datos": "https://example-telemetry-api.local/buscar.php",
        "endpoints_disponibles": {
            "/estado": "GET - Estado del modelo",
            "/entrenar": "POST - Entrenar modelo con datos históricos", 
            "/predecir": "POST - Predecir temperatura para fecha"
        }
    })

@app.route('/estado', methods=['GET'])
def estado():
    """Información del estado actual del modelo"""
    estado_info = {
        "modelo_entrenado": predictor.datos_entrenados,
        "registros_cargados": len(predictor.df) if predictor.df is not None else 0,
        "ultimo_entrenamiento": predictor.ultimo_entrenamiento.strftime('%d/%m/%Y %H:%M') if predictor.ultimo_entrenamiento else None,
        "años_disponibles": list(predictor.df['año'].unique()) if predictor.df is not None else []
    }
    
    if predictor.df is not None:
        estado_info["estadisticas"] = {
            "temperatura_promedio": round(predictor.df['temperatura'].mean(), 2),
            "temperatura_maxima": round(predictor.df['temperatura'].max(), 2),
            "temperatura_minima": round(predictor.df['temperatura'].min(), 2),
            "total_registros": len(predictor.df)
        }
    
    return jsonify(estado_info)

@app.route('/entrenar', methods=['POST'])
def entrenar_modelo():
    """Endpoint para entrenar el modelo con datos históricos"""
    try:
        print("🔄 SOLICITUD DE ENTRENAMIENTO RECIBIDA")
        
        # Cargar datos desde TU API
        print("📥 Paso 1: Cargando datos desde InfinityFree...")
        if not predictor.cargar_datos_desde_tu_api():
            return jsonify({
                "error": "No se pudieron cargar los datos desde la API. Verifica tu conexión y que la API esté disponible."
            }), 500
        
        # Entrenar modelo
        print("🎯 Paso 2: Entrenando modelo Random Forest...")
        if predictor.entrenar_modelo():
            predictor.guardar_modelo()
            
            respuesta = {
                "mensaje": "✅ Modelo Random Forest entrenado exitosamente",
                "estado": "listo_para_predicciones",
                "detalles": {
                    "registros_entrenados": len(predictor.df),
                    "años_disponibles": list(predictor.df['año'].unique()),
                    "ultimo_entrenamiento": predictor.ultimo_entrenamiento.strftime('%d/%m/%Y %H:%M'),
                    "caracteristicas_usadas": ['dia_anio', 'mes', 'dia', 'dia_semana', 'semana_año', 'año']
                }
            }
            
            return jsonify(respuesta)
        else:
            return jsonify({
                "error": "❌ Falló el entrenamiento del modelo. Revisa los datos de entrada."
            }), 500
            
    except Exception as e:
        error_msg = f"Error interno del servidor: {str(e)}"
        print(f"❌ {error_msg}")
        return jsonify({"error": error_msg}), 500

@app.route('/predecir', methods=['POST'])
def predecir():
    """Endpoint para predecir temperatura"""
    try:
        datos = request.get_json()
        
        if not datos:
            return jsonify({"error": "Se requiere un cuerpo JSON con la fecha"}), 400
        
        fecha = datos.get('fecha')
        
        if not fecha:
            return jsonify({"error": "Se requiere el campo 'fecha' en formato DD/MM/YYYY"}), 400
        
        # Validar formato de fecha
        try:
            datetime.strptime(fecha, '%d/%m/%Y')
        except ValueError:
            return jsonify({"error": "Formato de fecha inválido. Use DD/MM/YYYY"}), 400
        
        print(f"🔮 SOLICITUD DE PREDICCIÓN: {fecha}")
        resultado = predictor.predecir_temperatura(fecha)
        
        if "error" in resultado:
            return jsonify(resultado), 400
        else:
            return jsonify(resultado)
        
    except Exception as e:
        error_msg = f"Error procesando predicción: {str(e)}"
        print(f"❌ {error_msg}")
        return jsonify({"error": error_msg}), 500

# ================= INICIALIZACIÓN =================

print("=" * 60)
print("🚀 SERVICIO DE PREDICCIÓN DE TEMPERATURA BOLIVIA")
print("📚 Inicializando sistema...")
print("=" * 60)

# Intentar cargar modelo pre-entrenado
if os.path.exists('modelo_rf.pkl'):
    print("🔍 Buscando modelo pre-entrenado...")
    if predictor.cargar_modelo():
        print("✅ Modelo pre-entrenado cargado exitosamente")
    else:
        print("ℹ️ No se pudo cargar el modelo pre-entrenado")
else:
    print("📝 No se encontró modelo pre-entrenado. Se entrenará uno nuevo.")

print("🌐 Servidor Flask listo para recibir peticiones")
print("=" * 60)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)