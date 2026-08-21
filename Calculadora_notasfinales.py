VARIABLES = ["Esquema A: Examen 70% + Tareas 30%", "Esquema B: Examen 50% + Tareas 50%", "Esquema C: Examen 60% + Tareas 20% + Proyecto 20%", "Esquema D: Examen 40% + Tareas 30% + Proyecto 30%"]

def esquema_A(examen, tareas):
    """Calcula la nota final del esquema A"""
    return (examen * 0.70) + (tareas * 0.30)
def esquema_B(examen, tareas):
    """Calcula la nota final del esquema B"""
    return (examen * 0.50) + (tareas * 0.50)
def esquema_C(examen, tareas, proyectos):
    """Calcula la nota final del esquema C"""
    return (examen * 0.60) + (tareas * 0.20) + (proyectos * 0.20)
def esquema_D(examen, tareas, proyectos):
    """Calcula la nota final del esquema D"""
    return (examen * 0.40) + (tareas * 0.30) + (proyectos * 0.30)

calculo = {
    0: esquema_A,
    1: esquema_B,
    2: esquema_C,
    3: esquema_D,
}

def pedir_numero(mensaje):
    """Solicita un número al usuario y lo valida"""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido.")

def pedir_numero_correcto(mensaje):
    """Solicita un número al usuario y lo valida"""
    while True:
        numero = pedir_numero(mensaje)
        if 0 <= numero <= 5.0:
            return numero
        else:
            print("La escala limite es de 5.0")

def mostrar_menu():
    """Le muestra al usuario el menú de opciones"""
    print("\n" + "-" * 50)
    print("MENÚ DE OPCIONES")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("-" * 50 + "\n")

def calculo_nota():
    opcion = pedir_numero("Opción: ")
    while opcion not in calculo:
        print("Opción inválida.")
        opcion = pedir_numero("Opción: ")
    if opcion == 0 or opcion == 1:
        examen = pedir_numero_correcto("Ingrese la nota del exámen:")
        tareas = pedir_numero_correcto("Ingrese la nota de la tarea:")
        resultado = calculo[opcion](examen, tareas)
        print(f"El {VARIABLES[int(opcion)]} es: {resultado:.2f}")
    elif opcion == 2 or opcion == 3:
        examen = pedir_numero_correcto("Ingrese la nota del exámen:")
        tareas = pedir_numero_correcto("Ingrese la nota de la tarea:")
        proyectos = pedir_numero_correcto("Ingrese la nota del proyecto:")
        resultado = calculo[opcion](examen, tareas, proyectos)
        print(f"El {VARIABLES[int(opcion)]} es: {resultado:.2f}")

def mostrar_programa():
    """Muestra el programa al usuario."""
    mostrar_menu()
    calculo_nota()

mostrar_programa()
