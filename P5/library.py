from book import Book
from user import User

class Library:
    """
    Clase biblioteca.

    Atributos privados:
        libros: colección de libros de la biblioteca.
        usuarios: colección de usuarios de la biblioteca.
    """
    def __init__(self) -> None:
        self.__libros = []
        self.__usuarios = []

    def agregar_libros(self, libro: Book) -> None:
        """Añade un libro a la biblioteca."""
        self.__libros.append(libro)

    def eliminar_libros(self, libro: Book) -> None:
        """Elimina un libro de la biblioteca."""
        if libro in self.__libros:
            if libro.estado == False:
                self.__libros.remove(libro)
            else:
                print("No se puede eliminar un libro prestado.")
        else:
            print("El libro no existe en la biblioteca.")

    def registrar_usuarios(self, usuario: User) -> None:
        """Registra un usuario en la biblioteca."""
        self.__usuarios.append(usuario)

    def prestar_libros (self, libro: Book, usuario: User)->bool:
        """Comprobamos si el libro ha sido prestado. Para ello comprobamos que 
        libro y usuario hayan sido registrados y que no haya sido ya prestado."""
        if (libro in self.__libros and usuario in self.__usuarios):
            if libro.estado != True:
                libro.estado = True
                usuario.libros_prestados.append(libro)
                return True
        return False

    def devolver_libros (self, libro: Book, usuario: User) -> bool:
        """Realiza la devolucion del libro prestado. Comprueba que el libro y el usuario
        hayan sido registrados y que el libro ha sido prestado por ese usuario. Si se realiza correctamente 
        la operacion se devuelve True, en caso contrario False"""
        if (libro in self.__libros and usuario in self.__usuarios):
            if libro.estado == True and libro in usuario.libros_prestados:
                libro.estado = False
                usuario.libros_prestados.remove(libro)
                return True
        return False

    def buscar_libros (self, busqueda: str ) -> list[Book]:
        """ Busqueda de libros por título o autor. Las búsquedas serán parciales y sin distinguir
            mayúsculas"""
        result = []
        for libro in self.__libros:
            if busqueda.lower() in libro.titulo.lower() or busqueda.lower() in libro.autor.lower():
                result.append(libro)
        return result

    def mostrar_libros(self) -> None:
        """
        Muestra todos los libros de la biblioteca.
        """
        if len(self.__libros) == 0:
            print("No hay libros en la biblioteca.")
        else:
            for libro in self.__libros:
                print(libro)
                print("--------------------")

    """Metodos auxiliares usados en main.py para encontrar objetos segun su 
     ISBN o id """
    def buscar_por_isbn(self, isbn: str) -> Book | None:
        for libro in self.__libros:
            if libro.isbn == isbn:
                return libro
        return None

    def buscar_por_id(self, id: str) -> User | None:
        for usuario in self.__usuarios:
            if usuario.id == id:
                return usuario
        return None
    