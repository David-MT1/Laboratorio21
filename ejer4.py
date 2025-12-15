
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return True
        return False

    def devolver(self):
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.titulo} - {self.autor} ({self.anio}) [{estado}]"



class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamaño_mb):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamaño_mb = tamaño_mb

    def prestar(self):
        return True 

    def __str__(self):
        return super().__str__() + f" [Digital: {self.formato}, {self.tamaño_mb}MB]"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        for libro in self.libros:
            print(libro)

    def buscar_por_autor(self, autor):
        encontrado = False
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                print(libro)
                encontrado = True
        if not encontrado:
            print("No se encontraron libros de ese autor")

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                if libro.prestar():
                    print("Libro prestado con exito")
                else:
                    print("El libro ya está prestado")
                return
        print("Libro no encontrado.")



def menu():
    print("1. Listar libros")
    print("2. Prestar libro")
    print("3. Buscar libros por autor")
    print("4. Salir")


if __name__ == "__main__":
    biblioteca = Biblioteca()

    biblioteca.agregar_libro(Libro("El Principito", "Antoine de Saint-Exupéry", 1943))
    biblioteca.agregar_libro(Libro("Don Quijote", "Miguel de Cervantes", 1605))
    biblioteca.agregar_libro(Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967))
    biblioteca.agregar_libro(LibroDigital("Python Básico", "DAVIDCHIN", 2021, "PDF", 4.5))
    biblioteca.agregar_libro(LibroDigital("POO en Python", "DAVIDCHIN", 2023, "PDF", 3.2))

    while True:
        menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            print("\nLISTA DE LIBROS")
            biblioteca.listar_libros()

        elif opcion == "2":
            titulo = input("Ingrese el título del libro: ")
            biblioteca.prestar_libro(titulo)

        elif opcion == "3":
            autor = input("Ingrese el autor: ")
            biblioteca.buscar_por_autor(autor)

        elif opcion == "4":
            break

        else:
            print("Opción inválida, intente otra vez.")
