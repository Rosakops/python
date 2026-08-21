VARIABLES = ["Perímetro de un Cuadrado", "Perímetro de un Rectángulo", "Perímetro de un Círculo", "Perímetro de un Triángulo Equilátero"]

def peri_cuadrado(lado):
    """Calcula el perímetro de un cuadrado."""
    return 4 * lado

def peri_rectangulo(base, altura):
    """Calcula el perímetro de un rectángulo."""
    return 2 * (base + altura)

def peri_circulo(radio):
    """Calcula el perímetro de un círculo."""
    return 2 * 3.14159 * radio

def peri_triangulo_equilatero(lado):
    """Calcula el perímetro de un triángulo equilátero."""
    return 3 * lado

calculo = {
    0: peri_cuadrado,
    1: peri_rectangulo,
    2: peri_circulo,
    3: peri_triangulo_equilatero,
}

def pedir_numero(mensaje):
    """Pide al usuario un número."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido.")

def pedir_numero_correcto(mensaje):
    """Pide al usuario un número válido (mayor a 0)."""
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("Ingrese un dato válido")

def mostrar_menu():
    """Le muestra al usuario el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calcular_perimetro():
    """Calcula el perímetro de la figura seleccionada por el usuario."""
    opcion = pedir_numero("Opción: ")
    while opcion not in calculo:
        print("Opción inválida.")
        opcion = pedir_numero("Opción: ")
    if opcion == 0:
        lado = pedir_numero_correcto("Lado: ")
        resultado = calculo[0](lado)
        print(f"Perímetro: {resultado:.2f}")
    elif opcion == 1:
        base = pedir_numero_correcto("Base: ")
        altura = pedir_numero_correcto("Altura: ")
        resultado = calculo[1](base, altura)
        print(f"Perímetro: {resultado:.2f}")
    elif opcion == 2:
        radio = pedir_numero_correcto("Radio: ")
        resultado = calculo[2](radio)
        print(f"Perímetro: {resultado:.2f}")
    elif opcion == 3:
        lado = pedir_numero_correcto("Lado: ")
        resultado = calculo[3](lado)
        print(f"Perímetro: {resultado:.2f}")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calcular_perimetro()

mostrar_programa()
