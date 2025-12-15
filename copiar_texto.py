def copiar_archivo_texto(origen, destino):
    try:
        with open(origen, "r", encoding="utf-8") as f_origen:
            contenido = f_origen.read()

        with open(destino, "w", encoding="utf-8") as f_destino:
            f_destino.write(contenido)

        print("Archivo de texto copiado correctamente")

    except FileNotFoundError:
        print("Error: El archivo de origen no existe")
    except IOError:
        print("Error al leer o escribir el archivo")


# Programa principal
origen = input("Ingrese el archivo de origen: ")
destino = input("Ingrese el archivo de destino: ")

copiar_archivo_texto(origen, destino)
