
VARIABLES = ["Dólares a Euros", "Dólares a Libras", "Euros a Dólares", "Libras a Dólares"]

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo valida."""
    while True:
        try:
            return float(input(mensaje))

        except ValueError:
            print("\nIngrese un número válido\n")

def solicitar_monto():
    """Solicita un monto al usuario"""
    while True:
        monto = pedir_numero("\nIngrese un monto: ")
        if monto < 0:
            print("\nEl monto no puede ser negativo")
            continue
        return monto


def mostrar_monto(monto):
    """Muestra el monto"""
    print(f"\nEl monto es: {monto:.2f}")

def mostrar_menu():
    """Muestra el menú de conversiones."""
    print("\n" + "-" * 50)
    print("MENÚ DE CONVERSIONES")
    print(50 * "-" + "\n")

    for i in range(len(VARIABLES)):
        print(f"{i}. {VARIABLES[i]}")

    print("\n" + "-" * 50 + "\n")

def conversion(monto):
    """Realiza la conversión según la opción seleccionada."""
    opcion = pedir_numero("Seleccione una opción: ")
    while opcion not in range(len(VARIABLES)):
        print("\nOpción inválida")
        opcion = pedir_numero("Seleccione una opción: ")

    if opcion == 0:
        print(f"{monto * 0.87:.2f} Euros")
    elif opcion == 1:
        print(f"{monto * 0.74:.2f} Libras")
    elif opcion == 2:
        print(f"{monto * 1.15:.2f} Dólares")
    elif opcion == 3:
        print(f"{monto * 1.35:.2f} Dólares")

def mostrar_programa():
    """Muestra el programa completo."""
    monto = solicitar_monto()
    mostrar_monto(monto)
    mostrar_menu()
    conversion(monto)

mostrar_programa()
