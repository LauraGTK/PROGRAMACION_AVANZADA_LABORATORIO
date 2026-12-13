from citas import Citas
from paciente import Paciente
from excepciones import PeriodoCompletoError
class Medico:
    """Representa un médico de ambulatorio.
    Tiene asignados una serie de pacientes y gestiona las citas (organizadas en periodos de 30 minutos).
    Atributos privados:
        identif: str
        nombre: str
        horario: str
        pacientes: dict
        periodos: list [Citas]
        hora_periodo: list
    """

    #Atributo de clase que almacena la lista de horas "09:00", "09:30", etc.
    __hora_periodo: list[str] = []

    #Darle formato a la hora (__hora_periodo)
    for hora in range(24):
        if hora < 10:
            __hora_periodo.append(f"0{hora}:00")
            __hora_periodo.append(f"0{hora}:30")
        else:
            __hora_periodo.append(f"{hora}:00")
            __hora_periodo.append(f"{hora}:30")
    
    def __init__(self, identif: str, nombre: str, horario: str)-> None:
        self.__identif = identif
        self.__nombre = nombre
        self.__pacientes: dict[str, Paciente] = {}
        self.__periodos: list[Citas] = []
        self.horario = horario

    def __generar_periodos(self)->None:
        """Para determinar los periodos de atencion ofrecidos:
        Determinamos la hora de inicio y de finalización"""
        self.__periodos = []
        hora_ini = self.__horario [:5]
        hora_fin = self.__horario [6:]

        #Generamos los periodos del horario del medico
        for hora in Medico.__hora_periodo:
            if hora_ini <= hora < hora_fin:
                self.__periodos.append(Citas(hora))

    @property
    def identif(self)->str:
        """Permite consultar el identificador del médico."""  
        return self.__identif
    

    """Metodo que permite consultar y modificar el nombre del médico."""
    @property
    def nombre(self)->str:
        return self.__nombre
    
    @nombre.setter
    def nombre(self, nombre_medico: str)->None:
        if not isinstance (nombre_medico, str):
            raise TypeError("Debe introducir una cadena.")
        self.__nombre = nombre_medico

    """Metodo que permite consultar y modificar el horario del médico."""
    @property
    def horario(self)->str:
        return self.__horario
    
    @horario.setter
    def horario(self, horario_medico: str)->None:
        """Comprueba el formato del horario y lo modifica"""
        if not isinstance (horario_medico, str):
            raise TypeError("Debe introducir una cadena.")

        if len(horario_medico) != 11:
            raise ValueError("El formato es incorrecto. Debe ser:  hh:mm-hh:mm.")
        
        if horario_medico[2] != ":" or horario_medico[5] != "-" or horario_medico[8] != ":":
            raise ValueError("El formato es incorrecto. Debe ser:  hh:mm-hh:mm.")

        if not horario_medico.replace(":", "").replace("-", "").isdigit():
            raise ValueError("Debe introducir números.")

        #Comprobacion de que la hora correcta y que la de fin no es anterior a la de inicio
        hora_ini = horario_medico[:5]
        hora_fin = horario_medico[6:]

        if hora_ini not in Medico.__hora_periodo:
            raise ValueError("Hora de inicio incorrecta.")

        if hora_fin not in Medico.__hora_periodo and hora_fin != "24:00":
            raise ValueError("Hora de finalización incorrecta.")

        if hora_ini >= hora_fin:
            raise ValueError("La hora de inicio debe ser anterior a la de fin.")

        self.__horario = horario_medico
        self.__generar_periodos()



    def anadir_paciente(self, paciente: Paciente)-> None:
        """Recibe un objeto Paciente.
        Añade un paciente al diccionario de pacientes del médico.
        """
        self.__pacientes[paciente.identif] = paciente


    def obtener_paciente(self, id_paciente: str)-> Paciente|None:
        """Recibe el id del paciente.
        Devuelve el paciente asignado al medico
        """
        for clave, objeto in self.__pacientes.items():
            if clave == id_paciente:
                return objeto
        return None

    def anadir_cita_paciente(self, hora:str, id_paciente: str) -> bool:
        """Añade una cita para el paciente indicado (id_paciente), en el periodo correspondiente
        a la hora especificada
        """
        paciente = self.obtener_paciente(id_paciente)

        if paciente is None:
            return False

        for periodo in self.__periodos:
            if periodo.hora == hora:
                try:
                    periodo.anadir_paciente(paciente)
                    return True
                except PeriodoCompletoError:
                    return False

        return False

    def num_periodos(self)-> int:
        """Devuelve el número de periodos del médico."""
        return len(self.__periodos)

    def num_pacientes(self)-> int:
        """Devuelve el número de pacientes del médico."""
        return len(self.__pacientes)

    def total_pacientes_citados(self) -> int:
        """Devuelve el número total de pacientes citados."""
        total = 0

        for periodo in self.__periodos:
            total += periodo.num_pacientes_citados()

        return total

    def siguiente_cita(self)-> str:
        """Atiende al siguiente paciente en orden cronológico y FIFO."""

        for periodo in self.__periodos:
            if periodo.num_pacientes_citados() > 0:
                paciente = periodo.siguiente_paciente()
                return f"Paciente {paciente.identif}. {paciente.tipo()}. Hora: {periodo.hora}"

        return "No existen más citas pendientes para este médico."