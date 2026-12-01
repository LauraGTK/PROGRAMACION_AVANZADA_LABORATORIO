from typing import Callable

# Funciones lambda para operaciones matemáticas básicas
add = lambda *args: sum(args)
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b
divide = lambda a, b: a / b

add.__name__ = "add"
subtract.__name__ = "subtract"
multiply.__name__ = "multiply"
divide.__name__ = "divide"

# Decorador
def operation_logger(func):
    """
    Registra el nombre de la operación, las entradas y el resultado.
    """
    def wrapper(operation, *args, **kwargs):
        print(f"Operación: {operation.__name__}")
        print(f"Argumentos: {args}")
        print(f"Argumentos con nombre: {kwargs}")

        resultado = func(operation, *args, **kwargs)

        print(f"Resultado: {resultado}")
        print("--------------------")

        return resultado

    return wrapper


# Función para realizar operaciones matemáticas
@operation_logger
def math_operation(operation: Callable, *args, **kwargs) -> float | None:
    """
    Recibe una operación matemática y sus argumentos.
    Devuelve el resultado de la operación.
    """
    try:
        return operation(*args, **kwargs)

    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
        return None


# Pruebas
math_operation(add, 5, 3)
math_operation(subtract, 10, 4)
math_operation(multiply, 2, 6)
math_operation(divide, 15, 3)
math_operation(divide, 10, 0)
math_operation(add, 1, 2, 3, 4, 5)