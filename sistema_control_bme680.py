"""Módulo integrado de control hidroeléctrico y registros I2C (BME680).

Consolida la lógica de control del sensor ultrasónico Microsonic (Tarea 2)
y el mapa de memoria del sensor ambiental BME680 (Tarea 3) bajo PEP 8.
"""

MAX_INTENTOS = 3

MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}


def consultar_registro(mapa_registros, direccion):
    """Consulta de forma segura un registro en memoria con complejidad O(1)."""
    registro = mapa_registros.get(direccion.strip())
    if registro:
        print(f"[ÉXITO] Registro '{direccion}' activo.")
        print(f"  - Estado (status): {registro.get('status')}")
        print(f"  - Calibración (calib_val): {registro.get('calib_val')}")
        print(f"  - Límite operativo (limit): {registro.get('limit')}")
        return registro
    print(f"[ERROR] Dirección '{direccion}' no válida o no registrada.")
    return None


def ejecutar_control_bombeo(nivel_inicial=10, max_ciclos=15):
    """Simula el lazo de control hidráulico con sensor ultrasónico."""
    monitoreo = True
    nivel = nivel_inicial
    ciclo = 0

    while monitoreo and ciclo < max_ciclos:
        if nivel <= 0 or nivel >= 100:
            print(f"[{nivel}%] ERROR: Falla de lectura del sensor.")
            monitoreo = False
        elif nivel < 15:
            print(f"[{nivel}%] Control: Bomba encendida - Nivel bajo.")
            nivel += 5
        elif 15 <= nivel <= 85:
            print(f"[{nivel}%] Control: Operación hidráulica normal.")
            nivel += 2
        else:
            print(f"[{nivel}%] Control: Bomba apagada - Tanque lleno.")
            nivel -= 4
        ciclo += 1


if __name__ == "__main__":
    print("=" * 55)
    print(" SISTEMA INTEGRADO DE TELEMETRÍA Y CONTROL INDUSTRIAL ")
    print("=" * 55)
    consultar_registro(MAPA_BME680, "0x61")
    print("-" * 55)
    ejecutar_control_bombeo(nivel_inicial=10)
