class Book:
    """
    Clase libro.

    Atributos privados:
        titulo: título del libro.
        autor: nombre del autor del libro.
        isbn: ISBN del libro.
        estado: si el libro es prestado o no.
    """
    def __init__(self, titulo: str = "", autor: str = "", isbn: str = "", estado: bool = False) -> None:
        #Inicializa los atributos del libro
        #Debido al setter, podemos acceder a los atributos privados
        self.titulo = titulo
        self.autor = autor
        self.__isbn = isbn
        self.estado = estado

        
    @property
    def titulo(self) -> str:
        return self.__titulo
    
    @titulo.setter
    def titulo(self, titulo_libro: str)-> None:
        if not isinstance(titulo_libro, str):
            raise TypeError("Debe introducir una cadena.")
        self.__titulo = titulo_libro
    
    @property
    def autor(self) -> str:
        return self.__autor
    
    @autor.setter
    def autor(self, autor_libro: str)-> None:
        if not isinstance(autor_libro, str):
            raise TypeError("Debe introducir una cadena.")
        self.__autor = autor_libro

    #ISBN solo lectura, no necesitamos setter
    @property
    def isbn(self) -> str:
        return self.__isbn
  

    @property
    def estado(self) -> bool:
        return self.__estado
    @estado.setter
    def estado(self, estado_libro: bool)-> None:
        if not isinstance(estado_libro, bool):
            raise TypeError("Debe introducir un booleano.")
        self.__estado = estado_libro


    def __str__(self) -> str:
        if self.__estado == True:
            estado = "Prestado"
        else:
            estado = "Disponible"

        return (f"Titulo: {self.__titulo}\n"
                f"Autor: {self.__autor}\n"
                f"ISBN: {self.__isbn}\n"
                f"Estado: {estado}")

