import json
import os
from datetime import date
# Se importan las funciones exactas del proyecto base para no duplicar lógica
from datos import cargar_datos, guardar_datos

# Archivo que almacena las equivalencias de divisas
ARCHIVO_TASAS = "tasas_cambio.json"

def cargar_tasas_cambio():
    if not os.path.exists(ARCHIVO_TASAS):
        # Diccionario de configuración inicial con valores estándar de conversión
        config_defecto = {
            "moneda_base": "COP",
            "tasas": {
                "USD": 4000.0,
                "EUR": 4300.0,
                "COP": 1.0
            }
        }
        with open(ARCHIVO_TASAS, "w", encoding="utf-8") as f:
            json.dump(config_defecto, f, indent=4)
        return config_defecto
    
    # Si el archivo ya existe, se lee y se retorna su contenido mapeado
    with open(ARCHIVO_TASAS, "r", encoding="utf-8") as f:
        return json.load(f)


def recalcular_multimoneda():
    """
    Lógica Principal Core:
    1. Lee los gastos actuales y las tasas de cambio del mercado.
    2. Normaliza y procesa gastos antiguos o sin moneda asignada.
    3. Aplica las fórmulas de conversión matemática a la moneda base.
    4. Acumula y segmenta los totales por tiempos (hoy, semana, mes) y por categorías.
    5. Actualiza y persiste el estado final en gastos.json sin destruir datos previos.
    """
    print("\n==============================================")
    print("EJECUTANDO RECALCULO MULTIMONEDA (CONSOLA)")
    print("==============================================")
    
    # Recuperación del estado actual de los datos del negocio
    datos = cargar_datos()
    config_tasas = cargar_tasas_cambio()
    
    # Extracción de la moneda base
    moneda_base = config_tasas["moneda_base"]
    tasas = config_tasas["tasas"]
    
    # Control de flujo: Si no hay transacciones, se aborta el cálculo para evitar errores
    if "gastos" not in datos or not datos["gastos"]:
        print("No hay gastos registrados en gastos.json para procesar.")
        return

    #Inicialización explícita de acumuladores numéricos para los reportes financieros
    total_diario = 0.0
    total_semanal = 0.0
    total_mensual = 0.0
    total_general = 0.0
    categorias = {}
    
    # Captura de la fecha del sistema para realizar las auditorías temporales
    hoy = date.today()

#Manejo de retrocompatibilidad. Si el gasto es antiguo y no tiene 
        # el campo 'moneda_original', el sistema asume por defecto la moneda base.
    for g in datos["gastos"]:
        if "moneda_original" not in g:
            g["moneda_original"] = moneda_base

        # Resguardo del valor original de la transacción antes de cualquier mutación financiera    
        if "cantidad_original" not in g:
            g["cantidad_original"] = g["cantidad"]

        # Variables locales claras para procesar la fórmula de conversión    
        moneda_origen = g["moneda_original"]
        monto_original = g["cantidad_original"]
        
        # Validación de seguridad: Comprueba si la divisa del gasto existe en el JSON de tasas
        if moneda_origen not in tasas:
            print(f"Advertencia: Divisa '{moneda_origen}' no soportada. Se usa tasa 1.0")
            tasa_aplicada = 1.0
        else:
            tasa_aplicada = tasas[moneda_origen]

        # FÓRMULA DE CONVERSIÓN: Monto original multiplicado por su tasa de equivalencia base    
        monto_convertido = monto_original * tasa_aplicada
        
        # INYECTAR / ACTUALIZAR DATOS: Se guardan los resultados del cálculo en el diccionario 
        # del gasto para auditorías futuras, cumpliendo con no borrar ningún dato previo.
        g["monto_moneda_base"] = monto_convertido
        g["moneda_base_referencia"] = moneda_base
        
        total_general = total_general + monto_convertido
        
        # Agrupación por Categorías: Si la categoría no existe en el mapa, se inicializa en 0.0
        cat = g["categoria"]
        if cat not in categorias:
            categorias[cat] = 0.0
        categorias[cat] = categorias[cat] + monto_convertido
        
        fecha_gasto = date.fromisoformat(g["fecha"])
        
        if g["fecha"] == str(hoy):
            total_diario = total_diario + monto_convertido
            
        if (hoy - fecha_gasto).days <= 7:
            total_semanal = total_semanal + monto_convertido
            
        if fecha_gasto.month == hoy.month and fecha_gasto.year == hoy.year:
            total_mensual = total_mensual + monto_convertido

# PERSISTENCIA: Se guardan todas las conversiones calculadas de vuelta en el archivo gastos.json
    guardar_datos(datos)
    
    print(f"\n📈 REPORTES FINANCIEROS EN MONEDA BASE: {moneda_base}")
    print("-" * 50)
    print(f"• Total Diario (Hoy):      {total_diario:.2f} {moneda_base}")
    print(f"• Total Semanal (7 días):  {total_semanal:.2f} {moneda_base}")
    print(f"• Total Mensual (Este mes):{total_mensual:.2f} {moneda_base}")
    print(f"• Total Histórico General: {total_general:.2f} {moneda_base}")
    print("\n📂 DESGLOSE POR CATEGORÍA (Moneda Base):")
    
    # Renderizado iterativo de los totales acumulados por cada categoría de gasto
    for c, monto in categorias.items():
        print(f"  - {c}: {monto:.2f} {moneda_base}")
    print("==============================================\n")

# Punto de entrada de la aplicación cuando se ejecuta este script de forma directa desde la consola
if __name__ == "__main__":
    recalcular_multimoneda()