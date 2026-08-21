VARIABLES = ["Descuento del 10%", "Descuento del 25%", "Descuento del 50%", "Descuento del 70%"]
DESCUENTOS = [10, 25, 50, 70]

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo devuelve como un float."""
    while True:
        try:
            numero = float(input(mensaje))
            return numero

        except ValueError:
            print("\nIngrese un precio válido.\n")

def solicitar_precio():
    """Solicita al usuario un precio y lo devuelve como un float."""
    while True:
        precio = pedir_numero("Ingrese un precio: ")
        if precio > 0:
            return precio
        else:
            if precio == 0:
                print("\nEl precio no puede ser 0.\n")
            else:
                print("\nEl precio no puede ser negativo.\n")

def mostrar_precio(precio):
    """Muestra el precio formateado con dos decimales."""
    print(f"\nEl precio es: {precio:.2f} Dólares\n")

def mostrar_menu():
    """Muestra el menú de descuentos al usuario."""
    print("\n" + "-" * 50)
    print("MENÚ DE DESCUENTOS")
    print("-" * 50 + "\n")

    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("\n" + "-" * 50 + "\n")

def calculo_descuento(precio):
    """Aplica un descuento al precio y lo devuelve."""
    descuento = pedir_numero("Ingrese una opcion: ")

    while descuento not in range(len(VARIABLES)):
        print("\nIngrese una opción válida.\n")
        descuento = pedir_numero("Ingrese una opcion: ")
    porcentaje = DESCUENTOS[int(descuento)]
    print(f"\nEl valor ahorrado: {precio * porcentaje / 100:.2f} Dólares")
    print(f"El total con descuento: {precio * (1 - porcentaje / 100):.2f} Dólares")

def generar_programa():
    precio = solicitar_precio()
    mostrar_precio(precio)
    mostrar_menu()
    calculo_descuento(precio)

generar_programa()
