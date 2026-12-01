class User:
    """
    Clase usuario.

    Atributos privados:
        nombre: nombre del usuario.
        id: identificador del usuario.
        libros_prestados: lista de libros prestados.
    """
    def __init__(self, nombre: str = "", id: str = "") -> None:
        #Inicializa los atributos del usuario
        self.__nombre = nombre
        self.__id = id
        self.__libros_prestados = []

    @property
    def nombre(self) -> str:
        return self.__nombre
    @property
    def id(self) -> str:
        return self.__id
    @property
    def libros_prestados(self) -> list:
        return self.__libros_prestados

    def __str__(self) -> str:
        libros = []
        
        for libro in self.__libros_prestados:
            libros.append(libro.titulo)
            
        return (f"Nombre: {self.__nombre}\n"
                f"ID: {self.__id}\n"
                f"Libros prestados: {libros}")