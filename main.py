# Programa inicial de Biblioteca
import os

libro = []

            

# ------------------------- INICIO DE FUNCIONES -------------------------

def menu_principal():
    while True:
        os.system('cls')
        print("Bienvenido a la Biblioteca")
        print("1. Agregar libro")
        print("2. Mostrar libros")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")
        os.system('cls')

        if opcion == "0":
            print("Saliendo del programa...")
            pressEnter()
            break


        elif opcion == "1":
            codigo = validarCodigo(libro)
            titulo = validarTitulo(libro)
            autor = validarAutor(libro)
            anio_publicacion = validarAnio()
            cantidad = validarCantidad()

            libro.append({
                "codigo": codigo,
                "titulo": titulo,
                "autor": autor,
                "anio_publicacion": anio_publicacion,
                "cantidad": cantidad
            })

            print("Libro agregado exitosamente.")
            pressEnter()
        

        elif opcion == "2":
            if len(libro) == 0:
                print("No hay libros registrados.")
            else:
                for lib in libro:
                    print(f"Codigo: {lib['codigo']}")
                    print(f"Titulo: {lib['titulo']}")
                    print(f"Autor: {lib['autor']}")
                    print(f"Año de publicación: {lib['anio_publicacion']}")
                    print(f"Cantidad: {lib['cantidad']}")
                    print("-" * 20)

            pressEnter()

def pressEnter():
    input("Presione Enter para continuar...")


def validarCodigo(libro):
    while True:
        codigo = input("Ingrese el código del libro: ")
        if codigo == "":
            print("El código del libro no puede estar vacío.")
            pressEnter()
            continue
        for lib in libro:
            if codigo == lib['codigo']:
                print("El código del libro ya existe. Intente con otro código.")
                pressEnter()
                break
        else:
            return codigo
            

def validarTitulo(libro):
    while True:
        titulo = input("Ingrese el título del libro: ")
        if titulo == "":
            print("El título del libro no puede estar vacío.")
            pressEnter()
            continue
        for lib in libro:
            if titulo == lib['titulo']:
                print("El título del libro ya existe. Intente con otro título.")
                pressEnter()
                break
        else:
            return titulo

def validarAutor(libro):
    while True:
        autor = input("Ingrese el autor del libro: ")
        if autor == "":
            print("El autor del libro no puede estar vacío.")
            pressEnter()
            continue
        for lib in libro:
            if autor == lib['autor']:
                print("El autor del libro ya existe. Intente con otro autor.")
                pressEnter()
                break
        else:
            return autor
        
def validarAnio():
    while True:
        anio_publicacion = input("Ingrese el año de publicación del libro: ")

        if anio_publicacion == "":
            print("El año de publicación no puede estar vacío.")
            pressEnter()
            continue

        elif not anio_publicacion.isdigit():
            print("El año de publicación debe ser un número.")
            pressEnter()
            continue

        anio = int(anio_publicacion)
        if anio < 1500 or anio > 2026:
            print("El año de publicación debe estar entre 1500 y 2026.")
            pressEnter()
            continue

        return anio


def validarCantidad():
    while True:
        cantidad = input("Ingrese la cantidad de libros: ")

        if cantidad == "":
            print("La cantidad de libros no puede estar vacía.")
            pressEnter()
            continue

        elif not cantidad.isdigit():
            print("La cantidad de libros debe ser un número.")
            pressEnter()
            continue

        cantidad_int = int(cantidad)
        if cantidad_int < 0: # Profe puse 0 en caso de querer agregar un libro sin stock, pero si desea lo contrario, ponga 1 nomas.
            print("La cantidad de libros debe ser mayor a 0.")
            pressEnter()
            continue

        return cantidad_int

# ------------------------- FIN DE FUNCIONES -------------------------


menu_principal()