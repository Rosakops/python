VARIABLES = ["Propina del 10%", "Propina del 15%", "Propina del 18%", "Propina del 20%"]
PROPINAS = [10, 15, 18, 20]

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo devuelve como un float."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("\nIngrese un número válido.\n")

def solicitar_cuenta():
    """Solicita al usuario el total de la cuenta y lo devuelve como un float."""
    while True:
        cuenta = pedir_numero("Ingrese el total de la cuenta: ")
        if cuenta > 0:
            return cuenta
        else:
            if cuenta == 0:
                print("\nLa cuenta no puede ser 0.\n")
            else:
                print("\nLa cuenta no puede ser negativa.\n")

def mostrar_cuenta(cuenta):
    """Muestra el total de la cuenta al usuario."""
    print(f"\nLa cuenta es: {cuenta}\n")

def mostrar_menu():
    """Muestra el menú de propinas al usuario."""

    print("\n" + "-" * 50)
    print("PROPINAS DISPONIBLES:")
    print("-" * 50 + "\n")

    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")

    print("\n" + "-" * 50 + "\n")

def calculo_propina(cuenta):
    """Calcula la propina según la cuenta ingresada y la propina seleccionada."""
    opcion = pedir_numero("Seleccione una opción: ")

    while opcion not in range(len(VARIABLES)):
        print("\nOpción no válida.\n")
        opcion = pedir_numero("Seleccione una opción: ")

    while True:
        personas = pedir_numero("Ingrese el número de personas: ")
        if personas > 0 and personas == int(personas):
            break
        elif personas == 0:
            print("\nEl número de personas no puede ser 0.\n")
        elif personas < 0:
            print("\nEl número de personas no puede ser negativo.\n")
        else:
            print("\nEsta respuesta no acepta decimales.\n")

    descuentos = PROPINAS[int(opcion)]
    print(f"\nLa propina es: {cuenta * descuentos / 100:.2f} Dólares")
    print(f"\nEl total a pagar es: {cuenta * descuentos / 100 + cuenta:.2f} Dólares")
    print(f"\nCada persona debe pagar: {(cuenta + (cuenta * descuentos / 100)) / personas:.2f} Dólares\n")

def mostrar_programa():
    cuenta = solicitar_cuenta()
    mostrar_cuenta(cuenta)
    mostrar_menu()
    calculo_propina(cuenta)

mostrar_programa()
