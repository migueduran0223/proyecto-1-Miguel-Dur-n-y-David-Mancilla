from datos import cargar_datos, cargar_usuarios, guardar_usuarios
from funciones import registrar_gastos, listar_gastos, calcular_totales, generar_reporte, registrarse, ingresar

def menu_login():
    print("\n╔══════════════════════════════════╗")
    print("║  🔐  BIENVENIDO AL SISTEMA       ║")
    print("╠══════════════════════════════════╣")
    print("║  [1] Registrarme                 ║")
    print("║  [2] Ingresar                    ║")
    print("║  [3] Salir                       ║")
    print("╚══════════════════════════════════╝")

def iniciar_login():
    usuarios = cargar_usuarios()
    while True:
        menu_login()
        opcion = input("  Opción: ").strip()
        if opcion == "1":
            registrarse(usuarios)
        elif opcion == "2":
            usuario = ingresar(usuarios)
            if usuario:
                return usuario
        elif opcion == "3":
            print("  Hasta luego!")
            exit()
        else:
            print("  Opción no válida.")

def menu(usuario_activo):
    print("\n╔══════════════════════════════════╗")
    print( "║  💰  SIMULADOR DE GASTO DIARIO  ║")
    print(f"║  Usuario: {usuario_activo:<23}║")
    print( "╠══════════════════════════════════╣")
    print( "║  [1] Registrar gasto             ║")
    print( "║  [2] Listar gastos               ║")
    print( "║  [3] Ver totales                 ║")
    print( "║  [4] Generar reporte             ║")
    print( "║  [5] Salir                       ║")
    print( "╚══════════════════════════════════╝")

# ════════════════════════════════════
#          INICIO DEL PROGRAMA
# ════════════════════════════════════

usuario_activo = iniciar_login()
datos = cargar_datos()

while True:
    menu(usuario_activo)
    opcion = input("  Opción: ")

    if   opcion == "1":
        registrar_gastos(datos)
    elif opcion == "2":
        listar_gastos(datos)
    elif opcion == "3":
        calcular_totales(datos)
    elif opcion == "4": 
        generar_reporte(datos)
    elif opcion == "5":
        print("\n  Hasta luego!\n")
        break
    else:
        print("  Opción no válida.")
