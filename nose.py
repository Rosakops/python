VARIABLES = ["Santi", "Roy", "Chris"]

def pedir_numero(mensaje):
    while True:
        try:
            num = int(input(mensaje))
            return num
        except ValueError:
            print("Por favor, ingrese un número válido.")

bio = {
    "Santi": "El santi es cueco",
    "Roy": "Roy tiene laura",
    "Chris": "Christian tiene aura",
}

def menu():
    print("-" * 50)
    print("biografia")
    print("-" * 50 + "\n")
    for i in range(len(VARIABLES)):
        print(f"[{i}]. {VARIABLES[i]}")
    print("\n")

def numero():
    num = pedir_numero("Opción: ")
    while num not in range(len(VARIABLES)):
        print("Opción no válida.")
        num = pedir_numero("Opción: ")
    if num == 0:
        resultado = bio[VARIABLES[num]]
        print(resultado)
    elif num == 1:
        resultado = bio[VARIABLES[num]]
        print(resultado)
    elif num == 2:
        resultado = bio[VARIABLES[num]]
        print(resultado)

def programa():
    menu()
    numero()

programa()
