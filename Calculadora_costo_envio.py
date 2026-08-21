VARIABLES = ["Envío Local (hasta 5kg)", "Envío Nacional (hasta 5kg)", "Envío Local (más de 5kg)", "Envío Nacional (más de 5kg)"]

def local_hasta_5kg(kg):
    """Calcula el costo del envío local hasta 5kg."""
    return 5.00 + 0.50 * kg
def nacional_hasta_5kg(kg):
    """Calcula el costo del envío nacional hasta 5kg."""
    return 12.00 + 0.80 * kg
def local_mas_5kg(kg):
    """Calcula el costo del envío local más de 5kg."""
    return 5.00 + 0.30 * kg
def nacional_mas_5kg(kg):
    """Calcula el costo del envío nacional más de 5kg."""
    return 12.00 + 0.60 * kg

calculo = {
    0: local_hasta_5kg,
    1: nacional_hasta_5kg,
    2: local_mas_5kg,
    3: nacional_mas_5kg,
}

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido.")

def pedir_numero_correcto(mensaje):
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("Ingrese un dato válido.")

def mostrar_menu():
    """Le muestra al usuario el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calculo_envio():
    opcion = pedir_numero("Opción: ")
    while opcion not in calculo:
        print("Opción inválida.")
        opcion = pedir_numero("Opción: ")
    resultado = calculo[opcion](pedir_numero_correcto("Ingrese el peso en kg: "))
    print(f"El costo de {VARIABLES[int(opcion)]} es: {resultado:.2f}$")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calculo_envio()

mostrar_programa()
