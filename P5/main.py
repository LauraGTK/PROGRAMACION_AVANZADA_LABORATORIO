from utils import generar_id, crear_menu, leer_cadena
from book import Book
from user import User
from library import Library

def main() -> None:
    """
    Programa principal que permite gestionar la biblioteca mediante un menú de opciones.
    """
    #Creamos la biblioteca
    biblioteca = Library()

    #Lista con las 7 opciones (opciones_menu en utils.py)
    opciones_menu = [
        "Añadir un libro",
        "Eliminar un libro",
        "Registro de un usuario",
        "Realizar préstamo",
        "Realizar devolución",
        "Mostrar todos los libros",
        "Salir"
    ]


    while True:
        #Con la funcion creada en utils mostramos el menu y obtenemos la opcion
        op = crear_menu(opciones_menu)

        #Menu de opciones
        #OPCION 1. Añadir un libro, solicitando título y autor
        # y generando su ISBN.
        if op == 1:
            titulo = leer_cadena("Introduzca el título del libro: ")
            autor = leer_cadena("Introduzca el autor del libro: ")
            isbn = generar_id()

            #Creamos objeto Book
            libro = Book(titulo, autor, isbn)

            biblioteca.agregar_libros(libro)
            print("Libro añadido correctamente.")
            print(f"ISBN del libro: {isbn}")

        #OPCION 2. Eliminamos un libro búscandolo por su isbn
        elif op == 2:
            isbn = leer_cadena("Introduzca el ISBN del libro que desea eliminar: ")
            libro = biblioteca.buscar_por_isbn(isbn)

            if libro is not None:
                biblioteca.eliminar_libros(libro)
            else:
                print("El libro buscado no existe en la biblioteca.")
        
        #OPICION 3. Registramos a un usuario mediante la peticion de su nombre y generar_id
        elif op == 3:
            nombre = leer_cadena("Introduzca el nombre del usuario que desea registrar: ")
            id = generar_id()

            #Creamos objeto User
            usuario = User(nombre, id)

            #Registramos al usuario
            biblioteca.registrar_usuarios(usuario)
            print("Usuario registrado correctamente.")
            print(f"ID del usuario: {id}")

        #OPCION 4. Realizar préstamo
        elif op == 4:
            isbn = leer_cadena("Introduzca el ISBN del libro: ")
            id = leer_cadena("Introduzca el ID del usuario: ")
            libro = biblioteca.buscar_por_isbn(isbn)
            usuario = biblioteca.buscar_por_id(id)

            if libro is not None and usuario is not None:
                if biblioteca.prestar_libros(libro, usuario):
                    print("El préstamo se ha realizado correctamente.")
                else:
                    print("El libro ya ha sido prestado")
            else:
                print("El libro o el usuario no se encuentran en la lista.")

        #OPCION 5. Realizar devolución
        elif op == 5:
            isbn = leer_cadena("Introduzca el ISBN del libro: ")
            id = leer_cadena("Introduzca el ID del usuario: ")
            libro = biblioteca.buscar_por_isbn(isbn)
            usuario = biblioteca.buscar_por_id(id)
            
            if libro is not None and usuario is not None:
                if biblioteca.devolver_libros(libro, usuario):
                    print("El libro se ha devuelto correctamente.")
                else:
                    print("El libro no ha sido prestado a este usuario.")
            else:
                print("El libro o el usuario no se encuentran en la lista.")
            

        #OPCION 6. Visualizar biblioteca
        elif op == 6:
            biblioteca.mostrar_libros()
        
        #OPCION 7. Terminar: finaliza el programa.
        elif op == 7:
            print("Fin del programa")
            break



#FUNCION PRINCIPAL
if __name__ == "__main__":
    main()