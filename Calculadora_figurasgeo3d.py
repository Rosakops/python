VARIABLES = ["Volumen de un Cubo", "Volumen de una Esfera", "Volumen de un Cilindro", "Volumen de una Pirámide Cuadrangular"]

def pedir_numero(mensaje):
    """Solicita un mensaje al usuario y revisa por errores en el input"""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("\nIngrese un número válido.\n")

def pedir_numero_correcto(mensaje):
    """Solicita un dato al usuario y revisa por errores en el input"""
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("\nIngrese un dato válido\n")

def mostrar_menu():
    """Le muestra al usuario el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calculo_volumen():
    """Calcula el volumen de figura geométrica seleccionada por el usuario"""
    opcion = pedir_numero("Seleccione una opción:")
    while opcion not in range(len(VARIABLES)):
        print("\nOpción inválida.\n")
        opcion = pedir_numero("Seleccione una opción:")
    if opcion == 0:
        lado = pedir_numero_correcto("Ingrese el lado:")
        print(f"\nEl volumen del cubo es: {lado ** 3:.2f}")
    elif opcion == 1:
        radio = pedir_numero_correcto("Ingrese el radio:")
        print(f"El volumen de la esfera es: {(4/3) * 3.14159 * (radio ** 3):.2f}")
    elif opcion == 2:
        radio = pedir_numero_correcto("Ingrese el radio:")
        altura= pedir_numero_correcto("Ingrese la altura:")
        print(f"El volumen del cilindro es: {3.14159 * (radio ** 2) * altura:.2f}")
    elif opcion == 3:
        lado = pedir_numero_correcto("Ingrese un lado:")
        altura = pedir_numero_correcto("Ingrese la altura:")
        print(f"El volumen de la pirámide cuadrangular es: {((lado ** 2) * altura) / 3:.2f}")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calculo_volumen()

mostrar_programa()
