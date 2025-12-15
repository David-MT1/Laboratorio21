import geometria

def menu():
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Triángulo")
    print("4. Círculo")
    print("5. Salir")

while True:
    menu()
    opcion = input("Elige una opción: ")

    try:
        if opcion == "1":
            lado = float(input("Ingresa el lado del cuadrado: "))
            print("Área:", geometria.area_cuadrado(lado))

        elif opcion == "2":
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura del rectángulo: "))
            print("Área:", geometria.area_rectangulo(base, altura))

        elif opcion == "3":
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            print("Área:", geometria.area_triangulo(base, altura))

        elif opcion == "4":
            radio = float(input("Ingresa el radio del círculo: "))
            print("Área:", geometria.area_circulo(radio))

        elif opcion == "5":
            print("Programa finalizado")
            break

        else:
            print("Opción inválida")

    except ValueError:
        print("Error: debes ingresar valores numéricos")
