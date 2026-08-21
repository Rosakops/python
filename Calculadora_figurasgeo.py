

VARIABLES = ["Área de un Cuadrado", "Área de un Rectángulo", "Área de un Círculo", "Área de un Triángulo"]

def pedir_numero(mensaje):
    """Solicita un input al usuario y detecta inconsistencias en las respuestas."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("\nIngrese un número válido.\n")


def pedir_numero_positivo(mensaje):
    """Solicita un número al usuario y valida que sea mayor que 0."""
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("\nIngrese un número válido.\n")


def mostrar_menu():
    """Muestra el menú de opciones al usuario."""
    print("\n" + "-" * 50)
    print("MENÚ DE ÁREAS")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}] {VARIABLES[i]}")
    print("\n" + "-" * 50 + "\n")

def calculo_area():
    """Calcula el área de la figura seleccionada por el usuario."""
    opcion = pedir_numero("Seleccione una opción: ")
    while opcion not in range(len(VARIABLES)):
        print("\nOpción inválida.\n")
        opcion = pedir_numero("Seleccione una opción: ")
    if opcion == 0:
        lado = pedir_numero_positivo("Ingrese el lado: ")
        print(f"\nEl área del cuadrado es: {lado ** 2:.2f}\n")
    elif opcion == 1:
        a = pedir_numero_positivo("Ingrese la altura: ")
        b = pedir_numero_positivo("Ingrese la base: ")
        print(f"\nEl área del rectángulo es: {a * b:.2f}\n")
    elif opcion == 2:
        radio = pedir_numero_positivo("Ingrese el radio: ")
        print(f"\nEl área del círculo es: {3.14159 * radio ** 2:.2f}\n")
    elif opcion == 3:
        a = pedir_numero_positivo("Ingrese la altura: ")
        b = pedir_numero_positivo("Ingrese la base: ")
        print(f"\nEl área del triángulo es: {a * b / 2:.2f}\n")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calculo_area()

mostrar_programa()
