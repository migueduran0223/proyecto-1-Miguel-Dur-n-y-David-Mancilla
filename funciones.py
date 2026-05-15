from datetime import date
from datos import guardar_datos, guardar_usuarios

def registrar_gastos(datos):
    if "gastos" not in datos:
        datos["gastos"] = []
        
    categoria   = input("Categoría (comida/transporte/entretenimiento/otro): ").lower()
    try:
        cantidad    = float(input("Cantidad: "))
    except ValueError:
        print("  Error: La cantidad debe ser un número válido.")
        return
        
    descripcion = input("Descripción (opcional): ")

    gastos = {
        "fecha"      : str(date.today()),
        "categoria"  : categoria,
        "cantidad"   : cantidad,
        "descripcion": descripcion
    }

    datos["gastos"].append(gastos)
    guardar_datos(datos)
    print("  Gasto registrado.")

def listar_gastos(datos):
    gastos = datos["gastos"]
    if not gastos:
        print("  No hay gastos registrados.")
        return

    filtro = input("Filtrar por (categoria/fecha/ninguno): ").lower()

    if filtro == "categoria":
        cat = input("Categoría: ").lower()
        gastos = [g for g in gastos if g["categoria"] == cat]

    elif filtro == "fecha":
        print("Rango: dia / semana / mes")
        rango = input("Opción: ").lower()
        hoy = date.today()

        if rango == "dia":
            gastos = [g for g in gastos if g["fecha"] == str(hoy)]
        elif rango == "semana":
            gastos = [g for g in gastos
                      if (hoy - date.fromisoformat(g["fecha"])).days <= 7]
        elif rango == "mes":
            gastos = [g for g in gastos
                      if date.fromisoformat(g["fecha"]).month == hoy.month
                      and date.fromisoformat(g["fecha"]).year == hoy.year]

    print(f"\n{'Fecha':<12} {'Categoría':<18} {'Cantidad':>10}  Descripción")
    print("-" * 55)
    for g in gastos:
        print(f"{g['fecha']:<12} {g['categoria']:<18} {g['cantidad']:>10.2f}  {g['descripcion']}")

def calcular_totales(datos):
    gastos = datos["gastos"]
    if not gastos:
        print("  No hay gastos.")
        return

    print("\nRango: dia / semana / mes / todo")
    rango = input("Opción: ").lower()
    hoy = date.today()

    if rango == "dia":
        gastos = [g for g in gastos if g["fecha"] == str(hoy)]
    elif rango == "semana":
        gastos = [g for g in gastos
                  if (hoy - date.fromisoformat(g["fecha"])).days <= 7]
    elif rango == "mes":
        gastos = [g for g in gastos
                  if date.fromisoformat(g["fecha"]).month == hoy.month
                  and date.fromisoformat(g["fecha"]).year == hoy.year]

    total = sum(g["cantidad"] for g in gastos)
    categorias = {}
    for g in gastos:
        categorias[g["categoria"]] = categorias.get(g["categoria"], 0) + g["cantidad"]

    print(f"\n  Total: ${total:.2f}")
    print("  Por categoría:")
    for cat, monto in categorias.items():
        print(f"    {cat}: ${monto:.2f}")

def generar_reporte(datos):
    gastos = datos["gastos"]
    hoy = date.today()

    total = sum(g["cantidad"] for g in gastos)
    categorias = {}
    for g in gastos:
        categorias[g["categoria"]] = categorias.get(g["categoria"], 0) + g["cantidad"]

    reporte = []
    reporte.append("===== REPORTE DE GASTOS =====")
    reporte.append(f"Fecha: {hoy}")
    reporte.append(f"Total acumulado: ${total:.2f}")
    reporte.append("\nPor categoría:")
    for cat, monto in categorias.items():
        reporte.append(f"  {cat}: ${monto:.2f}")
    reporte.append("=" * 30)

    texto = "\n".join(reporte)
    print("\n" + texto)

    guardar = input("\n¿Guardar reporte en archivo? (s/n): ").lower()
    if guardar == "s":
        with open("reporte.txt", "w") as f:
            f.write(texto)
        print("  Reporte guardado en reporte.txt")

def registrarse(usuarios):
    print("\n── Registro ──")
    usuario = input("  Usuario: ").strip()
    if usuario in usuarios:
        print("  El usuario ya existe.")
        return
    contrasena = input("  Contraseña: ").strip()
    usuarios[usuario] = contrasena
    guardar_usuarios(usuarios)
    print(f"  Usuario '{usuario}' registrado.")

def ingresar(usuarios):
    print("\n── Iniciar sesión ──")
    usuario = input("  Usuario: ").strip()
    contrasena = input("  Contraseña: ").strip()
    if usuarios.get(usuario) == contrasena:
        print(f"  Bienvenido, {usuario}!")
        return usuario
    print("  Usuario o contraseña incorrectos.")
    return None