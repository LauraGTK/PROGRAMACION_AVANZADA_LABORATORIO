from ambulatorio import Ambulatorio
from medico import Medico
from paciente import Paciente, Adulto, Infantil
from citas import Citas
from utils import crear_menu, leer_cadena, leer_int
def main() -> None:
    """
    Programa principal que permite gestionar el ambulatorio
    mediante un menú de opciones.
    """
    #Lista con las 6 opciones (opciones_menu en utils.py)
    opciones_menu = [
        "Dar de alta médicos en el ambulatorio",
        "Dar de alta pacientes",
        "Solicitar y asignar una cita",
        "Atender la siguiente cita del médico en consulta",
        "Consultar el total de citas del día y el estado de la consulta",
        "Salir"
    ]

    #Creamos el ambulatorio
    nom_amb = leer_cadena("Introduzca el nombre del ambulatorio: ")
    ambulatorio = Ambulatorio(nom_amb)
    while True:
        #Con la funcion creada en utils mostramos el menu y obtenemos la opcion
        op = crear_menu(opciones_menu)

        #Menu de opciones
        #OPCION 1. Dar de alta médicos en el ambulatorio
        if op == 1:
            identif = leer_cadena("Introduzca el identificador del médico: ")
            nombre = leer_cadena("Introduzca el nombre del médico: ")
            horario = leer_cadena("Introduzca el horario del médico (hh:mm-hh:mm): ")
            
            #Como el setter de horario puede lanzar ValueError, usamos try-except
            try:
                #Creamos objeto Medico
                medico = Medico(identif, nombre, horario)

                #Añadimos el médico al ambulatorio
                ambulatorio.anadir_medico(medico)
                print("Médico añadido correctamente.")
            except ValueError:
                print("El horario introducido es incorrecto.")
            

        #OPCION 2. Dar de alta pacientes asignándolos a un médico
        elif op == 2:

            if ambulatorio.num_medicos() != 0:

                print("Los médicos disponibles son: ")

                for i in range(ambulatorio.num_medicos()):
                    print(f"{i + 1}. {ambulatorio.obtener_medico(i).nombre}")

                try:
                    #El usuario selecciona un médico
                    num = leer_int("Seleccione un médico: ")

                    if num < 1 or num > ambulatorio.num_medicos():
                        print("El médico seleccionado no existe.")
                        continue

                    medico = ambulatorio.obtener_medico(num - 1)

                    #Datos del paciente
                    identif = leer_cadena("Introduzca el identificador del paciente: ")
                    tipo = leer_cadena("Indique si es adulto o infantil: ")

                    if tipo.lower() == "adulto":

                        respuesta = leer_cadena("¿Está en activo? (si/no): ")

                        if respuesta.lower() not in ["si", "no"]:
                            print("Respuesta incorrecta.")
                            continue

                        en_activo = respuesta.lower() == "si"

                        pac = Adulto(identif, en_activo)

                    elif tipo.lower() == "infantil":

                        edad = leer_int("Introduzca la edad del paciente: ")
                        sexo = leer_cadena("Introduzca el sexo del paciente: ")

                        pac = Infantil(identif, edad, sexo.lower())

                    else:
                        print("Tipo de paciente incorrecto.")
                        continue

                    #Añadimos el paciente al médico seleccionado
                    medico.anadir_paciente(pac)
                    print("Paciente añadido correctamente.")

                except ValueError:
                    print("Los datos introducidos son incorrectos.")

            else:
                print("No hay médicos registrados en el ambulatorio.")

        #OPICION 3. Solicitar y asignar una cita a un paciente en una franja disponible de su médico
        elif op == 3:
            if ambulatorio.num_medicos() != 0:
                print("Los médicos disponibles son: ")
                for i in range(ambulatorio.num_medicos()):
                    print(f"{i +1}. {ambulatorio.obtener_medico(i).nombre}")
            
                try:
                    #El usuario selecciona un médico
                    num = leer_int("Seleccione un médico: ")
                    if num < 1 or num > ambulatorio.num_medicos():
                        print("El médico seleccionado no existe.")
                        continue
                    medico = ambulatorio.obtener_medico(num - 1)

                    #Datos del paciente
                    hora = leer_cadena("Introduzca la hora de la cita (hh:mm): ")
                    identif = leer_cadena("Introduzca el identificador del paciente: ")

                    if medico.anadir_cita_paciente(hora, identif):
                        print("Cita asignada correctamente.")
                    else:
                        print("No se ha podido asignar la cita.")
                    
                except ValueError:
                    print("Los datos introducidos son incorrectos.")            
            else:
                print("No hay médicos registrados en el ambulatorio.")  
        
        
        #OPCION 4. Atender la siguiente cita del médico en consulta.
        elif op == 4:
            if ambulatorio.num_medicos() != 0:
                print("Los médicos disponibles son: ")
                for i in range(ambulatorio.num_medicos()):
                    print(f"{i +1}. {ambulatorio.obtener_medico(i).nombre}\n")
                        
                try:
                    #El usuario selecciona un médico
                    num = leer_int("Seleccione un médico: ")
                    if num < 1 or num > ambulatorio.num_medicos():
                        print("El médico seleccionado no existe.")
                        continue
                    medico = ambulatorio.obtener_medico(num - 1)
            
                    print(medico.siguiente_cita())
                except ValueError:
                    print("Los datos introducidos son incorrectos.")            
            else:
                print("No hay médicos registrados en el ambulatorio.")  
                    
                    
        #OPCION 5. Consultar el total de citas del día y el estado de la consulta
        elif op == 5:
            if ambulatorio.num_medicos() != 0:
                print("Los médicos disponibles son: ")
                for i in range(ambulatorio.num_medicos()):
                    print(f"{i +1}. {ambulatorio.obtener_medico(i).nombre}")
                                    
                try:
                    #El usuario selecciona un médico
                    num = leer_int("Seleccione un médico: ")
                    if num < 1 or num > ambulatorio.num_medicos():
                        print("El médico seleccionado no existe.")
                        continue
                    medico = ambulatorio.obtener_medico(num - 1)

                    print("Datos del médico seleccionado: \n")    
                    print(f"Nombre: {medico.nombre}")
                    print(f"Horario: {medico.horario}")
                    print(f"Número de periodos: {medico.num_periodos()}")
                    print(f"Número de pacientes: {medico.num_pacientes()}")
                    print(f"Número de citas pendientes: {medico.total_pacientes_citados()}")
                    
                    if medico.total_pacientes_citados() != 0:
                        print(f"Estado de la consulta: Hay {medico.total_pacientes_citados()} citas pendientes.")
                    else:
                        print("Estado de la consulta: No hay citas pendientes.")
                
                except ValueError:
                    print("Los datos introducidos son incorrectos.")            
            else:
                print("No hay médicos registrados en el ambulatorio.")  
                                
        
        #OPCION 6. Terminar: finaliza el programa.
        elif op == 6:
            print("Fin del programa")
            break



#FUNCION PRINCIPAL
if __name__ == "__main__":
    main()