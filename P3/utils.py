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

#Esta funcion la utilizaremos en matriz.py en el método introducir
def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """
    Función auxiliar que solicita al usuario un número decimal.
    Si se introduce un valor no válido, se solicitar de nuevo.
    Parámetros:
    mensaje # El mensaje que se muestra al usuario
            # solicitando la entrada (str). Por defecto
            # "Introduce un número decimal: "
    Devuelve:
    El valor decimal introducido por el usuario (float)
    """

    while True:
            try:
                num = float(input(mensaje))
                return num
            except ValueError:
                print("Error. El número introducido debe ser decimal.")


#Funcion utilizada para el archivo main.py
def crear_menu(opciones_menu: list[str]) -> int:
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