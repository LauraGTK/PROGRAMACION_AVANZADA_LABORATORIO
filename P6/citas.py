from paciente import Paciente
from excepciones import PeriodoCompletoError, SinPacientesError
class Citas:
    #Atributo de clase
    __citas_por_periodo: int = 5

    def __init__(self, hora: str)->None:
        self.__hora = hora
        """La clave (str) es el identificador del paciente y el valor el objeto Paciente"""
        self.__pacientes_citados: dict[str, Paciente] = {}

    @property
    def hora(self)->str:
        """Devuelve la hora correspondiente al periodo"""
        return self.__hora

    def anadir_paciente (self, paciente: Paciente)-> None:
        """Añade un paciente al periodo si hay plazas disponibles.
        Si el periodo está completo-> expcepción PeriodoCompletoError.
        """
        if self.num_pacientes_citados() < Citas.__citas_por_periodo:
            self.__pacientes_citados[paciente.identif] = paciente
        else:
            raise PeriodoCompletoError ("El periodo está completo.")

    def siguiente_paciente(self)-> Paciente:
        """Atiende al siguiente paciente en orden FIFO, eliminandolo de la lista.
        Si no hay pacientes -> excepción
        """
        if self.num_pacientes_citados() != 0:
            #Obtenemos la primera clave para realizar el pop en el diccionario y respetar FIFO
            for clave in self.__pacientes_citados:
                primera_clave = clave
                break
            return self.__pacientes_citados.pop(primera_clave)
        else:
            raise SinPacientesError("No hay pacientes citados.")


    def num_pacientes_citados(self)-> int:
        """Devuelve el numero de pacientes citados."""
        return len(self.__pacientes_citados)
        
    @classmethod
    def asignar_citas_por_periodo(cls, n:int)-> None:
        """Permite establecer el numero maximo de pacientes por periodo."""
        if n > 0:
            cls.__citas_por_periodo = n
        
        else:
            raise ValueError ("Debe introducir un numero mayor que 0.")

    
