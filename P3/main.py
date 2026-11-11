from matriz import MatrizFloat
from utils import leer_int, crear_menu

def main() -> None:

    #Lista con las 7 opciones (opciones_menu en utils.py)
    opciones_menu = [
        "Construir matriz 1D",
        "Construir matriz 2D",
        "Construir matriz identidad",
        "Introducir matriz",
        "Mostrar matriz",
        "Operaciones con matrices",
        "Terminar"
    ]
    #Crear objeto MatrizFloat
    matriz = MatrizFloat()
    while True:
        #Con la funcion creada en utils mostramos el menu y obtenemos la opcion
        op = crear_menu(opciones_menu)

        #Menu de opciones
        #OPCION 1. Construir matriz 1D: permite crear un vector unidimensional con un número
        #definido de elementos.
        if op == 1:
            n_elementos = leer_int("Introduzca el número de elementos: ")
            matriz.crear_matriz1D(n_elementos)

        #OPCION 2. Construir matriz 2D: permite crear una matriz bidimensional definiendo el
        #número de filas y columnas
        elif op == 2:
            n_filas = leer_int("Introduzca el número de filas: ")
            n_columnas = leer_int("Introduzca el número de columnas: ")

            matriz.crear_matriz2D(n_filas, n_columnas)
        
        #OPICION 3. Construir matriz identidad: solicita al usuario el tamaño (n) y crea una matriz
        #identidad nXn mediante el método de clase matriz_identidad().
        elif op == 3:
            n = leer_int("Introduzca el tamaño de la matriz identidad nXn: ")
            matriz = MatrizFloat.matriz_identidad(n)

        #OPCION 4. Introducir matriz: permite al usuario ingresar los valores para la matriz creada.
        elif op == 4:
            matriz.introducir()

        #OPCION 5. Mostrar matriz: muestra los valores actuales de la matriz
        elif op == 5:
            matriz.mostrar()

        #OPCION 6. Operaciones con matrices: Lleva al usuario a un submenú donde se pueden
        #realizar las operaciones de suma y resta de matrices.
        elif op == 6:
            opciones_operaciones = [
                "Sumar matrices",
                "Restar matrices",
                "Volver al menú principal"
            ]

            op_operacion = crear_menu(opciones_operaciones)

            #Si tomamos la tercera opción volvemos al programa principal
            if op_operacion == 3:
                continue

            # Comprobamos que la primera matriz existe
            if not matriz.existe():
                print("Se debe crear una matriz primero.")
                continue

            #Creamos la segunda matriz 
            segunda_matriz = MatrizFloat()
            n_fil = leer_int("Introduzca el número de filas de la nueva matriz: ")
            n_col = leer_int("Introduzca el número de columnas de la nueva matriz: ")

            segunda_matriz.crear_matriz2D(n_fil, n_col)
            #Si no se ha creado de manera correcta
            if not segunda_matriz.existe():
                continue
            # Introducimos los elementos de la segunda matriz
            segunda_matriz.introducir()

            if op_operacion == 1:

                result = matriz.sumar_matrices(segunda_matriz)

            elif op_operacion == 2:

                result = matriz.restar_matrices(segunda_matriz)

            # Mostramos el resultado
            if result is not None:
                print("El resultado de la operación es:")
                result.mostrar()

        # OPCIÓN 7. Terminar: finaliza el programa.
        elif op == 7:

            print("Fin del programa")
            break


#FUNCION PRINCIPAL
if __name__ == "__main__":
    main()