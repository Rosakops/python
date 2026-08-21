

CANTIDAD_OPCIONES = 10


def solicitar_numero():
    """Recibe un numero ingresado por el usuario y lo devuelve como entero."""
    while True:
        try:
            num = int(input("\nIngrese un numero: "))
            return num
        except ValueError:
            print("Ingrese un numero valido.")


def mostrar_numero(num):
    """Imprime el numero recibido como argumento."""
    print(f"\nEl numero que usted ingresó es: {num}\n")

def tabla_multiplicaciones():
    """Imprime una tabla de multiplicaciones del 1 a CANTIDAD_OPCIONES"""

    print("-"*60)
    print("Multiplicaciones")
    print("-"*60)

    for i in range(1, CANTIDAD_OPCIONES + 1):
        print(f"[{i}] Multiplicar por {i}")
    print("-"*60)
    print(f"\n[{CANTIDAD_OPCIONES + 1}] Multiplicar por un numero de su eleccion")

def multiplicaciones(num):
    """Toma el argumento y lo multiplica por el multiplo seleccionado"""
    while True:
        try:
            preg = int(input("\nOpcion:"))
            if preg in range(1, CANTIDAD_OPCIONES + 2):
                if preg == CANTIDAD_OPCIONES + 1:
                    while True:
                        try:
                            preg = int(input("\n¿Por cual numero desea multiplicar su numero?:"))
                            break
                        except ValueError:
                            print("\nIngrese un numero valido.")

                print(f"\n{num} x {preg} = {num * preg}")
                break

            else:
                print("\nOpcion invalida. Elija otra opcion.")

        except ValueError:
            print("\nIngrese un numero valido.")


def ejecutar_programa():
    """ejecuta todas las funciones del codigo"""

    numero = solicitar_numero()
    mostrar_numero(numero)
    tabla_multiplicaciones()
    multiplicaciones(numero)

ejecutar_programa()
