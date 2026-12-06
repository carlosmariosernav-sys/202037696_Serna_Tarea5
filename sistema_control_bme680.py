# Integracion inicial Tarea 2 y Tarea 3
mapa_bme680 = {
"0x60": {"status": True, "calib_val": 12, "limit": 100},
"0x61": {"status": True, "calib_val": 55, "limit": 200},
"0x62": {"status": False, "calib_val": 88, "limit": 90}
}

monitoreo = True
nivel = 10

def inicio():
    registro = mapa_bme680.get("0x61")
    print("Registro encontrado:", registro)
    global monitoreo, nivel
    ciclos = 0
    while monitoreo and ciclos < 5:
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif nivel >= 15 and nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4
        ciclos += 1

inicio()
