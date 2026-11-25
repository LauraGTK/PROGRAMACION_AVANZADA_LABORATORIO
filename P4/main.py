import P2 as p
from P4 import Empleado, Cliente, RegistroDiario
from utils import leer_int, leer_cadena, crear_menu

def main() -> None:
    """
    Programa principal que permite gestionar el registro diario
    de empleados y clientes mediante un menú de opciones.
    """
    #Creamos registro diario
    registro = RegistroDiario()

    #Lista con las 8 opciones (opciones_menu en utils.py)
    opciones_menu = [
        "Introducir empleado",
        "Introducir cliente",
        "Buscar por nombre (y edad)",
        "Mostrar registro diario",
        "Mostrar empleados",
        "Visualizar persona por índice",
        "Combinar registros diarios",
        "Salir"
    ]


    while True:
        #Con la funcion creada en utils mostramos el menu y obtenemos la opcion
        op = crear_menu(opciones_menu)

        #Menu de opciones
        #OPCION 1. Registrar un objeto empleado, solicitando nombre, edad,
        #catregoría, antiguedad y fecha de nacimiento
        
        if op == 1:
            nombre = leer_cadena("Introduzca el nombre del empleado: ")
            edad = leer_int("Introduzca la edad del empleado: ")
            categoria = leer_cadena("Introduzca su categoria: ")
            antiguedad = leer_int("Introduzca la antiguedad del empleado: ")
            
            #Para introducir la hora de nacimiento usamos la clase Time empleada en la Practica 2
            nacio = None
            while nacio is None:
                hora = leer_cadena("Introduzca la hora de nacimiento (HH:MM:SS AM/PM): ")
                nacio = p.Time.from_string(hora)
            #El método from_string() devuelve None si la hora no es válida, por lo tanto volvemos a solicitar hasta que sea correcta
        
            #Creamos el objeto empleado
            empleado = Empleado(nombre, edad, categoria, antiguedad, nacio)
            #Añadir el empleado al registro diario
            registro.agregar_persona(empleado)


        #OPCION 2. Registrar un objeto cliente, solicitando nombre, edad,
        #su dni y fecha de nacimiento
        
        elif op == 2:
            nombre = leer_cadena("Introduzca el nombre del cliente: ")
            edad = leer_int("Introduzca la edad del cliente: ")
            dni = leer_cadena("Introduzca su DNI: ")
            
                        
            #Para introducir la hora de nacimiento usamos la clase Time empleada en la Practica 2
            nacio = None
            while nacio is None:
                hora = leer_cadena("Introduzca la hora de nacimiento (HH:MM:SS AM/PM): ")
                nacio = p.Time.from_string(hora)
            #El método from_string() devuelve None si la hora no es válida, por lo tanto volvemos a solicitar hasta que sea correcta
                    
            #Creamos el objeto cliente
            cliente = Cliente(nombre, edad, dni, nacio)
            #Añadir el cliente al registro diario
            registro.agregar_persona(cliente)
        
        #OPICION 3. Solicitar el nombre y la edad de una persona y buscarla en el registro
        elif op == 3:
            nombre = leer_cadena("Introduzca el nombre de la persona buscada: ")
            edad = leer_int("Introduzca la edad de la persona buscada: ")
            
            encontrado = False
            #Comprobar si coinciden el nombre y la edad
            for persona in registro:
                if persona.nombre == nombre and persona.edad == edad:
                    encontrado = True

                    #En el enunciado se indica qaue se debe especificar si empleado o cliente
                    if registro.es_empleado(persona):
                        print("La persona es un empleado")
                    else:
                        print("La persona es un cliente")
                    
                    persona.visualizar()
            #En el caso de no encontrar coincidencia
            if not encontrado:
                print("No se ha encontrado ninguna coincidencia.")
        
        
        #OPCION 4. Mostrar el registro diario
        elif op == 4:
            registro.visualizar_registro()

        #OPCION 5. Mostrar empleados del registro
        elif op == 5:
            registro.visualizar_empleados()

        #OPCION 6. Visualizar persona por índice
        elif op == 6:
            indice = leer_int("Introduzca el índice de la persona que desea visualizar: ")

            try:
                if indice < 0:
                    raise IndexError
                
                persona = registro[indice]
                persona.visualizar()

            except IndexError:
                print("Error. El índice introducido no existe.")
        
        
        #OPCION 7. Combinar dos registros en uno solo 
        elif op == 7:
            otro_registro = RegistroDiario()


            # Tomamos de la opcion 1 (empleado)
            nombre = leer_cadena("Introduzca el nombre del empleado: ")
            edad = leer_int("Introduzca la edad del empleado: ")
            categoria = leer_cadena("Introduzca su categoria: ")
            antiguedad = leer_int("Introduzca la antiguedad del empleado: ")

            # Introducir la hora de nacimiento
            nacio = None
            while nacio is None:
                hora = leer_cadena("Introduzca la hora de nacimiento (HH:MM:SS AM/PM): ")
                nacio = p.Time.from_string(hora)
            #Creamos el objeto empleado
            empleado = Empleado(nombre, edad, categoria, antiguedad, nacio)
            #Añadir el empleado al registro diario
            otro_registro.agregar_persona(empleado)



            # Tomamos de la opcion 2 (cliente)
            nombre = leer_cadena("Introduzca el nombre del cliente: ")
            edad = leer_int("Introduzca la edad del cliente: ")
            dni = leer_cadena("Introduzca su DNI: ")      
                                    
            #Para introducir la hora de nacimiento usamos la clase Time empleada en la Practica 2
            nacio = None
            while nacio is None:
                hora = leer_cadena("Introduzca la hora de nacimiento (HH:MM:SS AM/PM): ")
                nacio = p.Time.from_string(hora)
            #El método from_string() devuelve None si la hora no es válida, por lo tanto volvemos a solicitar hasta que sea correcta
                               
            #Creamos el objeto cliente
            cliente = Cliente(nombre, edad, dni, nacio)
            #Añadir el cliente al registro diario
            otro_registro.agregar_persona(cliente)

            # Combinar ambos registros y actualizar el registro principal
            registro = registro + otro_registro

            # Mostrar mensaje de confirmacion de actualizacion correcta del registro
            print("Los registros se han combinado correctamente.")
        # OPCIÓN 8. Terminar: finaliza el programa.
        elif op == 8:

            print("Fin del programa")
            break


#FUNCION PRINCIPAL
if __name__ == "__main__":
    main()