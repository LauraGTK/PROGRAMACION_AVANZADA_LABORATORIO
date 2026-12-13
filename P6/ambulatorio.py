from medico import Medico
class Ambulatorio:
    """
    Representa un centro de asistencia médica primaria.
    Recibe el nombre, no es necesario recibir la lista ya que inicialmente está vacía.
    Atributos privados:
        nombre: str
        lista: Medico
    """
    def __init__(self, nombre: str = "")-> None:
        self.__nombre = nombre
        self.__medico: list[Medico] = []

    @property
    def nombre(self)->str:
        return self.__nombre

    
    @nombre.setter
    def nombre(self, nombre_ambulatorio: str)-> None:
        """Permite modificar el nombre del ambulatorio."""
        if not isinstance (nombre_ambulatorio, str):
            raise TypeError ("Debe introducir una cadena.")
        self.__nombre = nombre_ambulatorio
    

    def anadir_medico(self, medico: Medico)-> None:
        """Añade un objeto Medico a la lista de médicos"""
        self.__medico.append(medico)

    def obtener_medico(self, i: int)-> Medico:
        """Método que devuelve el objeto Medico que está en la posicion i de la lista."""
        return self.__medico[i]

    def num_medicos(self)-> int:
        return len(self.__medico)

