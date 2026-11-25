import P2 as p
from typing import List
class Ficha:
    """
    Clase base que representa a una persona.

    Atributos privados:
        nombre: nombre de la persona.
        edad: edad de la persona.
        nacio: hora de nacimiento mediante la clase Time.
    """
    def __init__(self, nombre: str = "", edad: int = 0, nacio: p.Time | None = None) -> None:
        #Inicializa los atributos de la persona
        self.__nombre = nombre
        self.__edad = edad

        if nacio is None:
            self.__nacio = p.Time()
            self.__nacio.set_time(12, 0, 0, "AM")
        else: 
            self.__nacio = nacio


    @property
    def nombre(self) -> str:
        return self.__nombre
    @property
    def edad(self) -> int:
        return self.__edad
    @property
    def nacio(self) -> p.Time:
        return self.__nacio

    def visualizar(self) -> None:
        print(f"Nombre: {self.__nombre}")
        print(f"Edad: {self.__edad}")
        print(f"Hora de nacimiento: {p.show_time(self.__nacio)}")

class Empleado(Ficha):
    """
    Clase derivada de Ficha que representa a un empleado.

    Atributos privados adicionales:
        categoria: categoría profesional del empleado.
        antiguedad: años de antigüedad en la empresa.
    """
    def __init__(self, nombre: str = "", edad: int = 0,  categoria: str = "", antiguedad: int = 0, nacio: p.Time | None = None ) -> None:
        super().__init__(nombre, edad, nacio)
        self.__categoria = categoria
        self.__antiguedad = antiguedad
        
    @property
    def categoria(self) -> str:
        return self.__categoria
    @property
    def antiguedad(self) -> int:
        return self.__antiguedad

    def visualizar(self) -> None:
        super().visualizar()
        print(f"Categoría: {self.__categoria}")
        print(f"Antiguedad: {self.__antiguedad}")

class Cliente(Ficha):
    """
    Clase derivada de Ficha que representa a un cliente.

    Atributos privados adicionales:
        dni: documento de identidad del cliente.
    """
    def __init__(self, nombre: str = "", edad: int = 0,  dni: str ="", nacio: p.Time | None = None ) -> None:
        super().__init__(nombre, edad, nacio)
        self.__dni = dni
        
    @property
    def dni(self) -> str:
        return self.__dni

    def visualizar(self) -> None:
        super().visualizar()
        print(f"DNI: {self.__dni}")

    #Método mágico
    def __eq__(self, value: object) -> bool:
        if isinstance(value, Cliente):
            return self.nombre == value.nombre and self.edad == value.edad
        return False
    
class RegistroDiario:
    """
    Clase que representa el registro diario de una empresa.

    Atributos privados:
        personas: lista de empleados y clientes registrados.
    """
    def __init__(self) -> None:
        self.__personas: List[Ficha] = []

    def agregar_persona(self, persona: Ficha) -> None:
        if isinstance(persona, (Empleado, Cliente)):
            self.__personas.append(persona)

    def visualizar_registro(self) -> None:
        for p in self.__personas:
            p.visualizar()

    def visualizar_empleados(self) -> None:
        for p in self.__personas:
            if isinstance(p, Empleado):
                p.visualizar()

    def es_empleado(self, persona: Ficha) -> bool:
        if isinstance(persona, Empleado):
            return True
        else:
            return False

    def __getitem__(self, indice: int) -> Ficha:
        return self.__personas[indice]

    def __add__(self, otro: "RegistroDiario") -> "RegistroDiario":
        nuevo_registro = RegistroDiario()
        #Agregamos las personas del primer registro
        for p in self.__personas:
            nuevo_registro.agregar_persona(p)

        #Agregamos las personas del segundo registro
        for p in otro.__personas:
            nuevo_registro.agregar_persona(p)
        
        return nuevo_registro