def copiar_texto(origen, destino):
    with open(origen, "r", encoding="utf-8") as f_origen:
        contenido = f_origen.read()

    with open(destino, "w", encoding="utf-8") as f_destino:
        f_destino.write(contenido)

    print("Archivo de texto copiado correctamente")


def copiar_binario(origen, destino):
    with open(origen, "rb") as f_origen:
        contenido = f_origen.read()

    with open(destino, "wb") as f_destino:
        f_destino.write(contenido)

    print("Archivo binario copiado correctamente")

while True:
    print("\nCOPIAR ARCHIVOS")
    print("1. Copiar archivo de texto")
    print("2. Copiar archivo binario")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        origen = input("Archivo de origen: ")
        destino = input("Archivo de destino: ")
        copiar_texto(origen, destino)

    elif opcion == "2":
        origen = input("Archivo de origen: ")
        destino = input("Archivo de destino: ")
        copiar_binario(origen, destino)

    elif opcion == "3":
        print("Programa finalizado")
        break

    else:
        print("Opción inválida")
