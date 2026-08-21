VARIABLES = ["Metros a Pies", "Kilómetros a Millas", "Pulgadas a Centímetros", "Yardas a Metros"]

def metros_pies(metros):
    """Convierte metros a pies"""
    return metros * 3.28084

def kilometros_millas(kilometros):
    """Convierte kilómetros a millas"""
    return kilometros * 0.621371

def pulgadas_centimetros(pulgadas):
    """Convierte pulgadas a centimetros"""
    return pulgadas * 2.54

def yardas_metros(yardas):
    """Convierte yardas a metros"""
    return yardas * 0.9144

calculos = {
    0: metros_pies,
    1: kilometros_millas,
    2: pulgadas_centimetros,
    3: yardas_metros,
}

def pedir_numero(mensaje):
    """Solicita un mensaje al usuario y revisa por errores en el input"""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido.")

def pedir_numero_correcto(mensaje):
    """Solicita un dato al usuario y revisa por errores en el input"""
    while True:
        numero = pedir_numero(mensaje)
        if numero > 0:
            return numero
        else:
            print("Ingrese un número válido.")

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calcular_longitud():
    """Calcula la longitud según la opción seleccionada"""
    opcion = pedir_numero("Opción:")
    while opcion not in calculos:
        print("Opción inválida.")
        opcion = pedir_numero("Opción:")
    valor = pedir_numero_correcto("Valor:")
    resultado = calculos[opcion](valor)
    print(f"Resultado: {resultado:.2f}")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calcular_longitud()

mostrar_programa()
