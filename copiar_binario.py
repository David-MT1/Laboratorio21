def copiar_archivo_binario(origen, destino):
    try:
        with open(origen, "rb") as f_origen:
            with open(destino, "wb") as f_destino:
                while True:
                    bloque = f_origen.read(1024)
                    if not bloque:
                        break
                    f_destino.write(bloque)

        print("Archivo binario copiado correctamente")

    except FileNotFoundError:
        print("Error: El archivo de origen no existe")
    except IOError:
        print("Error al leer o escribir el archivo")


# Programa principal
origen = input("Ingrese el archivo de origen: ")
destino = input("Ingrese el archivo de destino: ")

copiar_archivo_binario(origen, destino)
