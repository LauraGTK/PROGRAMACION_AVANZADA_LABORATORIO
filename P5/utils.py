from typing import List
import uuid
#Funcion utilizada para el archivo main.py
def leer_int(mensaje: str = "Introduce un número entero: ") -> int:
    """
    Función auxiliar que lee un número entero del teclado.
    Si se introduce un valor no válido, se solicita de nuevo.

    Parámetros:
    mensaje # El mensaje que se muestra al usuario
            # solicitando la entrada (str). Por defecto
            # "Introduce un número entero: "
    Devuelve:
    int: El valor entero introducido por el usuario.
    """
    while True:
        try:
            num = int(input(mensaje))
            return num
        except ValueError:
            print("Error. El número introducido debe ser entero.")



def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """
    Solicita al usuario un número decimal.
    Si el valor no es válido, vuelve a solicitarlo.
    """
    while True:
        try:
            num = float(input(mensaje))
            return num
        except ValueError:
            print("Error. El número introducido debe ser decimal.")


def leer_cadena(mensaje: str = "Introduce una cadena de texto: ") -> str:
    """
    Solicita al usuario una cadena de texto.
    Si la cadena está vacía, vuelve a solicitarla.
    """
    while True:
        cadena = input(mensaje)

        if cadena.strip() != "":
            return cadena
        else:
            print("Error. La cadena no puede estar vacía.")
#Funcion utilizada para el archivo main.py
def crear_menu(opciones_menu: List[str]) -> int:
    """
    Función que muestra un menú de opciones y solicita al usuario
    que seleccione una opción válida.
    Parámetros:
    opciones_menu # lista de opciones a mostrar en el menú
                # (list)
    Devuelve:
    El número de opción seleccionado por el usuario (int)
    """
    for i in range(len(opciones_menu)):
        print(f"{i + 1}. {opciones_menu[i]}")

    opcion = leer_int("Selecciona una opción: ")

    # Comprobamos que la opcion introducida sea válida
    while opcion < 1 or opcion > len(opciones_menu):
        print("Opción incorrecta.")
        opcion = leer_int("Selecciona una opción: ")
    
    return opcion


def generar_id() -> str:
    """
    Genera un identificador aleatorio de 8 caracteres
    para usuarios y libros.
    """
    identificador = uuid.uuid4() #identificador aleatorio
    identificador = str(identificador) #convertimos a cadena
    return identificador[:8]  # obtenemos los ocho primeros caracteres