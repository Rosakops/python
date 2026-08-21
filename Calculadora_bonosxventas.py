VARIABLES = ["Nivel Bronce: Bono 5%", "Nivel Plata: Bono 10%", "Nivel Oro: Bono 15% + Bono fijo $50", "Nivel Platino: Bono 20% + Bono fijo $100"]

def nivel_bronce(monto):
    """Calcula la comisión para el nivel Bronce."""
    comision = monto * 0.05
    return comision
def nivel_plata(monto):
    """Calcula la comisión para el nivel Plata."""
    comision = monto * 0.1
    return comision
def nivel_oro(monto, meta):
    """Calcula la comisión para el nivel Oro."""
    comision = monto * 0.15
    if meta == 1:
        comision += 50
    return comision
def nivel_platino(monto, meta):
    """Calcula la comisión para el nivel Platino."""
    comision = monto * 0.2
    if meta == 1:
        comision += 100
    return comision

calculo = {
    0: nivel_bronce,
    1: nivel_plata,
    2: nivel_oro,
    3: nivel_platino,
}

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo valida."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido.")

def pedir_numero_correcto(mensaje):
    """Solicita un número al usuario y lo valida para que sea mayor a 0."""
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("Ingrese un número válido.")

def mostrar_menu():
    """Le muestra al usuario el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calculo_bono(monto, nivel):
    """Calcula el bono según el nivel seleccionado."""
    opcion = pedir_numero("Opción: ")
    while opcion not in calculo:
        print("Opción no válida.")
        opcion = pedir_numero("Opción: ")
