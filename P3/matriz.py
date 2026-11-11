import numpy as np
from utils import leer_float
class MatrizFloat:
    """
    Clase que representa una matriz dinámica 1D/2D.
    Atributos de clase:
    TIPO_DATO #Tipo de dato por defecto (np.float32)
    Atributos de instancia (protegidos):
    matriz # Almacena la matriz (utilice numpy)
    nfil # Almacena número de filas de la matriz (int)
    ncol # Almacena número de columnas de la matriz (int)
    """
    TIPO_DATO = np.float32

    #De tipo instancia, no devuelve nada, solo inicializa
    def __init__(self) -> None:
        """
        Inicializador. No recibe parámetros adicionales.
        Inicializa el atributo matriz con None y los atributos
        nfil y ncol a 0
        """
        self._matriz = None
        self._nfil = 0
        self._ncol = 0

    # Método de clase porque crea una nueva instancia de MatrizFloat.
    @classmethod
    def matriz_identidad(cls, n: int) -> "MatrizFloat":
        """
        Método de clase que crea y devuelve una nueva
        instancia de MatrizFloat configurada como matriz
        identidad de tamaño n x n
        Parámetros:
        El tamaño n de la matriz
        Devuelve:
        Nueva instancia con matriz identidad creada
        (MatrizFloat)
        """
        #NOTA: Utilice “eye” de numpy para crear la matriz identidad
        #Comprobamos que el número introducido sea válido
        if n <= 0:
            print("Error: el tamaño debe ser positivo.")
            return None
        # Creamos un nuevo objeto de la clase
        nueva_matriz = cls()

        nueva_matriz._matriz = np.eye(n, dtype=cls.TIPO_DATO)

        # Guardamos las dimensiones
        nueva_matriz._nfil = n
        nueva_matriz._ncol = n

        return nueva_matriz

    #Método estático ya que no necesitamos acceder a self ni a cls, solo comparar
    @staticmethod
    def mismas_dimensiones(m1: "MatrizFloat", m2: "MatrizFloat") -> bool:
        """
        Método para comparar dimensiones.
        Parámetros:
        m1 #Primera matriz a comparar (MatrizFloat)
        m2 #Segunda matriz a comparar (MatrizFloat)
        Devuelve:
        bool: True si ambas matrices tienen el mismo número de
        filas y columnas, y False en caso contrario
        (o si alguna no está creada)
        """
    #Comprobación de que no están vacías
        if m1._matriz is None or m2._matriz is None:
            return False

        if m1._nfil == m2._nfil and m1._ncol == m2._ncol:
            return True
        else:
            return False

    def crear_matriz2D(self, nFil: int, nCol:int) -> None:
        """
        Método para crear una matriz bidimensional de ceros.
        Asigna valores de filas y columnas según parámetros.
        Parámetros:
        nFil: Número de filas (int)
        nCol: Número de columnas (int)
        """

        #Comprobamos que los valores introducidos son válidos
        if nFil <= 0 or nCol <= 0:
            print("Las dimensiones deben ser positivas.")
            return

        #Los datos introducidos deben ser de TIPO_DATO
        self._matriz = np.zeros ((nFil, nCol), dtype = self.TIPO_DATO)
        self._nfil = nFil
        self._ncol = nCol

    def crear_matriz1D(self, nElementos: int) -> None:
        """
        Método para crear una matriz unidimensional de ceros.
        Usa crear_matriz2D para asignar 1 fila y n columnas.
        Parámetros:
        nElementos: Número de elementos de la fila (int)
        """
        #Ya que crear_matriz2D ya comprueba que los valores introducidos sean válidos y actualiza las filas y columnas
        self.crear_matriz2D(1, nElementos)
        
    def existe(self) -> bool:
        """
        Método que verifica si matriz está creada y no está vacía
        Devuelve:
        True si existe, de lo contrario False
        """
        if self._matriz is not None and self._matriz.size >0:
            return True
        else:
            return False


    def introducir(self) -> None:
        """
        Método que solicita por consola el valor numérico decimal
        para cada posición (i, j) de la matriz.
        Da error si se intenta introducir datos sin haber creado la
        matriz previamente.
        """
        #Como se nos indica en el enunciado debemos comprobar que la matriz existe
        if not self.existe():
            print("Error. Debe crear la matriz antes de untroducir los valores.")
            return

        for i in range(self._nfil):
            for j in range(self._ncol):

                #Introducimos un valor numérico decimal
                valor = leer_float(f"Introduce el elemento [{i}][{j}]: ")

                self._matriz [i, j] = valor

    def mostrar(self) -> None:
        """
        Método para mostrar las dimensiones y los elementos de la
        matriz. Si la matriz no existe (existe() == False), muestra
        un mensaje advirtiéndolo
        """
        if not self.existe():
            print("La matriz no existe")
        else:
            print("Las dimensiones de la matriz son:")
            print("\n Número de filas: ",self._nfil)
            print("\n Número de columnas: ", self._ncol)
            print("\n La matriz es: \n")
            print(self._matriz)
            
    # ===========================================================
    # OPERACIONES ALGEBRAICAS
    # ===========================================================

    def sumar_matrices(self, otra_matriz: "MatrizFloat" ) -> "MatrizFloat | None" :
        """
        Método que suma la matriz actual con otra matriz.

        Parámetros:
        otra_matriz: objeto de MatrizFloat con la matriz a sumar
        Devuelve:
        Un nuevo objeto MatrizFloat con la matriz resultante de
        la suma.
        """
        #Nota: Las dimensiones de ambas matrices deben coincidir.

        #Debemos comprobar que las matrices existen y que sus dimensiones coinciden
        if not self.existe():
            print("La primera matriz no existe.")
            return None
        elif not otra_matriz.existe():
            print("La segunda matriz no existe.")
            return None

        if not MatrizFloat.mismas_dimensiones(self, otra_matriz):
            print("Las matrices tienen distintas dimensiones.")
            return None

        #Creamos un objeto para guardar el resultado
        resultado = MatrizFloat()
        #La matriz resultante debe tener las mismas dimensiones
        resultado.crear_matriz2D(self._nfil, self._ncol)

        resultado._matriz = self._matriz + otra_matriz._matriz
        return resultado

    def restar_matrices(self, otra_matriz: "MatrizFloat") -> "MatrizFloat | None":
        """ 
        Método que resta la matriz actual con otra matriz.

        Parámetros:
        otra_matriz: objeto de MatrizFloat con la matriz a restar
        Devuelve:
        Un nuevo objeto MatrizFloat con la matriz resultante de
        la resta.
        """
        #Nota: Las dimensiones de ambas matrices deben coincidir.
        if not self.existe():
            print("La primera matriz no existe.")
            return None
        elif not otra_matriz.existe():
            print("La segunda matriz no existe.")
            return None
        
        if not MatrizFloat.mismas_dimensiones(self, otra_matriz):
            print("Las matrices tienen distintas dimensiones.")
            return None
        
        #Creamos un objeto para guardar el resultado
        resultado = MatrizFloat()
        #La matriz resultante debe tener las mismas dimensiones
        resultado.crear_matriz2D(self._nfil, self._ncol)
        
        resultado._matriz = self._matriz - otra_matriz._matriz
        return resultado