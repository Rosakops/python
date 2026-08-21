VARIABLES = ["Volumen de un Cubo", "Volumen de una Esfera", "Volumen de un Cilindro", "Volumen de una Pirámide Cuadrangular"]

def calcular_cubo(lado):
    """Calcula el volumen de un cubo"""
    return lado ** 3

def calcular_esfera(radio):
    """Calcula el volumen de una esfera"""
    return (4/3) * 3.14159 * (radio ** 3)

def calcular_cilindro(radio, altura):
    """Calcula el volumen de un cilindro"""
    return 3.14159 * (radio ** 2) * altura

def calcular_piramide(lado, altura):
    """Calcula el volumen de una pirámide cuadrada"""
    return ((lado ** 2) * altura) / 3

calculos = {
    0: calcular_cubo,
    1: calcular_esfera,
    2: calcular_cilindro,
    3: calcular_piramide,
}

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
    """Calcula el volumen de la figura seleccionada"""
    opcion = int(pedir_numero("Opción: "))
    while opcion not in calculos:
        print("\nIngrese una opción válida.\n")
        opcion = int(pedir_numero("Opción: "))
    if opcion == 0:
        lado = pedir_numero_correcto("Lado: ")
        resultado = calculos[0](lado)
        print(f"\nEl volumen del cubo es: {resultado:.2f}\n")
    elif opcion == 1:
        radio = pedir_numero_correcto("Radio: ")
        resultado = calculos[1](radio)
        print(f"\nEl volumen de la esfera es: {resultado:.2f}\n")
    elif opcion == 2:
        radio = pedir_numero_correcto("Radio: ")
        altura = pedir_numero_correcto("Altura: ")
        resultado = calculos[2](radio, altura)
        print(f"\nEl volumen del cilindro es: {resultado:.2f}\n")
    elif opcion == 3:
        lado = pedir_numero_correcto("Lado: ")
        altura = pedir_numero_correcto("Altura: ")
        resultado = calculos[3](lado, altura)
        print(f"\nEl volumen de la pirámide es: {resultado:.2f}\n")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calculo_volumen()

mostrar_programa()
