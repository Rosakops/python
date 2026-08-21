
VARIABLES = ["Celsius a Fahrenheit", "Celsius a Kelvin", "Fahrenheit a Celsius"]

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo devuelve como un float."""
    while True:
        try:
            return float(input(mensaje))

        except ValueError:
            print("\nIngrese un valor numérico válido.\n")


def solicitar_temperatura():
    """Solicita la temperatura al usuario y la devuelve como un float."""
    return pedir_numero("\nIngrese la temperatura: ")

def mostrar_temperatura(temp):
    """Muestra la temperatura ingresada por el usuario."""
    print(f"\nLa temperatura ingresada es: {temp} °C\n")

def mostrar_menu():
    """Muestra el menú de opciones para la conversión de temperatura."""
    print("\n" + "-" * 40)
    print("CONVERSION DE TEMPERATURA")
    print(40 * "-" + "\n" )

    for i in range(1, (len(VARIABLES) + 1)):
        print(f"[{i}]. {VARIABLES[i - 1]}")

    print("\n" + 40 * "-" + "\n")


def conversiones(temp):
    """Realiza las conversiones de temperatura según la opción seleccionada por el usuario."""
    opcion = pedir_numero("Seleccione una opción: ")
    while opcion not in range(1, (len(VARIABLES) + 1)):
        print("\nOpción inválida.\n")
        opcion = pedir_numero("Seleccione una opción: ")

    if opcion == 1:
        print(f"\n{temp} °C = {temp * 9/5 + 32:.2f} °F")
    elif opcion == 2:
        print(f"\n{temp} °C = {temp + 273.15:.2f} K")
    elif opcion == 3:
        temp_f = pedir_numero("\nIngrese la temperatura en °F: ")
        print(f"\n{temp_f} °F = {(temp_f - 32) * 5/9:.2f} °C")

def mostrar_programa():
    temp = solicitar_temperatura()
    mostrar_temperatura(temp)
    mostrar_menu()
    conversiones(temp)

mostrar_programa()
