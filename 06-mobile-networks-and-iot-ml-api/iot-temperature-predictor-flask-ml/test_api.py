import requests

# Probar el endpoint que trae TODOS los datos
url = "https://example-telemetry-api.local/api.php"

print(f"Consultando TODOS los datos desde: {url}\n")
print("Por favor espera 30-60 segundos...\n")

try:
    response = requests.get(url, timeout=90)
    
    print(f"✅ Status Code: {response.status_code}")
    print(f"   Content-Type: {response.headers.get('Content-Type')}\n")
    
    if response.status_code == 200:
        print(f"Primeros 200 caracteres de respuesta:")
        print(response.text[:200])
        print("\n" + "="*60 + "\n")
        
        data = response.json()
        print(f"✅ JSON parseado correctamente")
        print(f"   Total registros: {len(data)}")
        
        if len(data) > 0:
            print(f"\n   Primer registro: {data[0]}")
            print(f"   Último registro: {data[-1]}")
            
            # Verificar estructura
            if 'Anio' in data[0] and 'Temperatura' in data[0]:
                print(f"\n✅ Estructura de datos correcta")
                print(f"   Años disponibles: {sorted(set([d['Anio'] for d in data[:100]]))}")
            else:
                print(f"\n⚠️ Estructura inesperada. Claves: {data[0].keys()}")
        else:
            print("\n⚠️ El arreglo está vacío")
    else:
        print(f"\n❌ Error HTTP: {response.status_code}")
        print(f"Respuesta: {response.text[:500]}")
        
except requests.exceptions.Timeout:
    print("❌ TIMEOUT: El servidor tardó más de 90 segundos")
    print("   InfinityFree puede estar bloqueando la conexión")
    
except requests.exceptions.ConnectionError as e:
    print(f"❌ ERROR DE CONEXIÓN: {e}")
    print("   Verifica que https://example-telemetry-api.local/api.php funcione en tu navegador")
    
except Exception as e:
    print(f"❌ ERROR INESPERADO: {e}")
    import traceback
    traceback.print_exc()