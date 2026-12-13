from abc import ABC, abstractmethod
class Paciente (ABC):
    """Representa a un paciente dado de alta en un ambulatorio, 
    asignado a un médico conctreto
    """
    def __init__(self, identif: str) -> None:
        self.__identif = identif

    @property
    def identif(self)-> str:
        """Devuelve el identificador del paciente"""
        return self.__identif

    @abstractmethod
    def tipo(self) -> str:
        pass


class Adulto(Paciente):
    def __init__(self, identif: str, en_activo: bool)-> None:
        super().__init__(identif)
        #en_activo indica si el paciente adulto se encuentra o no en activo
        self.__en_activo = en_activo

    def tipo(self)-> str:
        return "Es adulto"

    def esta_activo (self)->bool:
        """Podemos devolver directamente en_activo ya que es un booleano"""
        return self.__en_activo

    
class Infantil(Paciente):
    def __init__(self, identif: str, edad: int, sexo: str)-> None:
            super().__init__(identif)
            #No podemos hacer return "La edad...", ya que devuelve None, no una cadena de texto
            if edad < 0:
                raise ValueError ("La edad debe ser mayor o igual que 0.")
            
            self.__edad=edad
            self.__sexo = sexo

    def tipo(self)-> str:
        return "Es infantil"
    
    def es_varon(self)-> bool:
        if self.__sexo == "masculino":
            return True
        return False

    