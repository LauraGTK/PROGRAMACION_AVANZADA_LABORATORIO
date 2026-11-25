import re   #Para la funcion form_string

class Time:
   """
      Clase que representa una hora en formato AM/PM o 24 horas.

      Atributos de clase:
      TIME_FORMATS # p. ej.: "AM", "PM", "24 HOURS"
      time_count = 0 # Cuenta el número de objetos Time creados
      
      Atributos:
         # Los atributos deben ser privados y exponerse mediante
         # property
         hours       # Guarda las horas
                     # (1 a 12 en AM/PM, 0 a 23 en 24 HOURS)
         minutes     # Guarda los minutos (0 a 59)
         seconds     # Guarda los segundos (0 a 59)
         time_format # Guarda el formato: "AM", "PM" o "24 HOURS"
   """

   """ATRIBUTOS DE CLASE"""

   TIME_FORMATS = ("AM", "PM", "24 HOURS") #usamos tupla ya que no hay que modificar valores
   time_count = 0 #contador de objetos



#Para definir los métodos, seguimos una regla general:
#Método de instancia ->necesita acceder a los atributos del objeto
#Método de clase ->consulta un atributo compartido por todos los objetos
#Método de estático ->no necesita acceder al estado del objeto ni de la clase

   #Método de instancia ya que necesita inicializar los atributos propios de cada objeto
   def __init__(self):    
      """
      Inicializa los atributos a 0.
      Es el único método que se le pasa parámetros como ejemplo
      """

      """ATRIBUTOS inicializados a 0"""
      self.__hours = 0    #atributos privados
      self.__minutes = 0
      self.__seconds = 0
      self.__time_format = "24 HOURS"
      Time.time_count += 1    #Cada vez que creemos un objeto el contador aumenta

   #Propiedades de instancia para consultar un atributo del objeto 
   @property
   def hours(self) -> int:
      return self.__hours
   @property
   def minutes(self) -> int:
      return self.__minutes
   @property
   def seconds(self) -> int:
      return self.__seconds
   @property
   def time_format(self) -> str:
      return self.__time_format

   #      METODOS DE LA CLASE
   #Método de instancia porque necesita comprobar y modificar el formato en el objeto
   def __assign_format(self, time_format: str) -> bool: 
      """
      Comprueba que time_format tiene un valor correcto y lo asigna al atributo correspondiente.
      Lo convierte a mayúsculas para evitar problemas de capitalización.
      Args:
      time_format: cadena con el formato de hora ("AM", "PM" o "24 HOURS").
      Devuelve:
      True si el formato es correcto, False en caso contrario.
      """

      #Convertimos en mayúsculas
      time_format = time_format.upper()

      #Comprobamos que es válido
      if time_format in Time.TIME_FORMATS:

         #Usamos self, ya que debemos modificar el formato
         self.__time_format = time_format
         #Si es válido
         return True
      #Si no es válido
      else:
         return False



   #Método de instancia, consulta el formato de la hora (objeto)
   def __is_24hour_format(self) -> bool:
      """
      Comprueba si el formato de la hora es "24 HOURS".
      Devuelve:
      True si formato es "24 HOURS", False en caso contrario.
      """
      #Comprueba si es 24 HOURS, si son iguales devuelve TRUE si no, FALSE
      if self.__time_format == "24 HOURS":
         return True
      else: 
         return False 


   #Método de instancia, comprueba los atributos de hora, minutos, segundos y del formato
   def _is_valid_time(self) -> bool:
      """
      Comprueba si la hora es correcta según el formato.
      Devuelve:
      True si la hora es correcta, False en caso contrario.
      """

      """
      Para que la hora sea correcta se debe cumplir:
      - Horas:  depende del formato, si 24 HOURS debe estar entre 0 y 23, si AM o PM entre 1 y 12
      - Minutos: entre 0 y 59
      - Segundos: entre 0 y 59"""

      #Comprobación de las horas
      if self.__is_24hour_format():
         if 0<= self.__hours <= 23:
            pass                #Usamos pass ya que si hacemos return True, nunca se llegaría a ejecutar la comprobacion de minutos y segundos
         else: 
            return False
      else:
         if 1 <= self.__hours <=12:
            pass
         else: 
            return False
      #Comprobación minutos
      if 0<= self.__minutes <= 59:
         pass
      else: 
         return False
      #Comprobación segundos
      if 0<= self.__seconds <= 59:
         pass
      else: 
         return False

      return True

      
   #Método de instancia ya que modifica los atributos de un objeto concreto
   #Ya que la hora nos la proporcionan desde fuera del método
   def set_time(self, hours: int, minutes: int, seconds: int, time_format: str) -> bool:
      """
      Asigna una hora.
      Args:
      hours: horas (1 a 12 en AM/PM, 0 a 23 en 24 HOURS).
      minutes: minutos (0 a 59).
      seconds: segundos (0 a 59).
      time_format: formato ("AM", "PM" o "24 HOURS").
      Devuelve:
      True si la hora se pudo asignar correctamente,
      False en caso contrario.
      """
      #Debemos guardar los valores anteriores por si los nuevos introducidos no son correctos
      ant_hours = self.__hours
      ant_minutes = self.__minutes
      ant_seconds = self.__seconds
      ant_format = self.__time_format

      #Formato válido
      if self.__assign_format(time_format):
         pass
      else:
         return False

      #Nuevos valores
      self.__hours = hours
      self.__minutes = minutes
      self.__seconds = seconds
      #No es necesario añadir self.__time_format = time_format ya que assign format ya lo hace
      #Si es valido el formato
      if self._is_valid_time():
         return True

      #Si no es válido, mantenemos los valores anteriores y devolvemos False
      self.__hours = ant_hours
      self.__minutes = ant_minutes
      self.__seconds = ant_seconds
      self.__time_format = ant_format

      return False


   #Método de instancia, devuelve valores almacenados en el objeto
   """
   Recuperamos la hora introducida y devolvemos la hora en orden (por eso hacemos uso de la tupla)"""
   def get_time(self) -> tuple[int, int, int, str]:
      """
      Devuelve la hora actual del objeto.
      """
      return self.__hours, self.__minutes, self.__seconds, self.__time_format 

   #Método de clase porque crea una nueva instancia Time usando cls
   @classmethod
   def from_string(cls, time_string: str) -> "Time | None":
      """
      Crea una nueva instancia de Time a partir de una cadena.
      Args:
      time_string: cadena con la hora en el formato
      "HH:MM:SS FORMATO", donde FORMATO es AM, PM o
      24 HOURS.
      Devuelve:
      Una instancia de Time con la hora leída.
      Si la cadena no es válida, muestra un mensaje.
      """
      # Importe el módulo 're' para expresiones regulares
      # Defina el patrón que reconoce las cadenas de hora
      # El patrón debe reconocer cadenas como
      # "14:30:00 24 HOURS" o "02:45:30 PM"
      # Use re.match para comprobar si time_string encaja
      #PASOS:
      # Extraiga horas, minutos, segundos y formato de los grupos
      # Cree una instancia de Time
      # Asigne la hora con los valores extraídos, convertidos a
      # entero
      # Devuélva la instancia
      # Muestre mensaje si el formato de la cadena no es válido
      
      
      # Comprobar el formato de la cadena con un patrón
      patron = r"^(\d{2}):(\d{2}):(\d{2})\s+(AM|PM|24 HOURS)$"

      #¿La cadena cumple el patrón?
      result = re.match(patron, time_string.upper())

      if result is None:
         print("Error: formato de hora incorrecto.")
         return None

      # Extraemos los valores de la cadena
      hours = int(result.group(1))
      minutes = int(result.group(2))
      seconds = int(result.group(3))
      time_format = result.group(4)

      # Creamos un nuevo objeto Time
      nueva_hora = cls()

      # Asignamos los valores utilizando set_time()
      if nueva_hora.set_time(hours, minutes, seconds, time_format):
         return nueva_hora

      print("Error: la hora introducida no es válida.")
      return None

   #Método estático, valida un formato sin necesitar los atributos de un objeto ni de una clase
   @staticmethod
   def is_valid_format(time_format: str) -> bool: 
      """
      Comprueba si un formato de hora dado es válido.
      Args:
      time_format: cadena con el formato de hora a comprobar.
      Devuelve:
      True si el formato es válido (AM, PM o 24 HOURS),
      False en caso contrario.
      """
      #Para comprobar el formato vamos a convertirlo a mayúscula
      time_format = time_format.upper()
      
      if time_format in ("AM", "PM", "24 HOURS"):
         return True
      else:
         return False


   #Método de clase, consulta el contador de objetos
   @classmethod
   def get_time_count(cls) -> int:
      """
      Devuelve el número de objetos de la clase que se han
      creado.
      Devuelve:
      Un número entero de objetos Time creados.
      """
      return cls.time_count

#----------FUNCION FUERA DE CLASE---------
def show_time (time: Time) -> str:
   """Convierte la hora en una cadena
   Args
   time(Time): objeto que contiene la hora
   Devuelve:
   Cadena str: hora o mensaje de error"""

   if time is not None:
      #Recuperamos los valores de la tupla de la funcion get_time
      hours, minutes, seconds, time_format = time.get_time()

      #Ya que los valores de horas, minutos y segundos son enteros, los convertimos a cadena
      hora = str(hours)
      minutos = str(minutes)
      segundos = str(seconds)

      #Añadimos un cero delante si solo tienen una cifra
      if hours < 10:
         hora = "0" + hora

      if minutes < 10:
         minutos = "0" + minutos
      
      if seconds < 10:
         segundos = "0" + segundos
            
      result = hora + ":" + minutos + ":" + segundos + " " + time_format

      return result
   else:
      return "Hora no disponible"

#-------FUNCION MAIN CON MENÚ------------
def main() -> None:

   #Creamos un objeto time llamado hora
   hora = Time ()
   """
   # PRUEBA TEMPORAL DEL CONTADOR
   print("Número de objetos creados:", Time.get_time_count())

   hora2 = Time()

   print("Número de objetos creados:", Time.get_time_count())
   """
   #Repetir hasta seleccionar: 4. Terminar
   while True:
      print("\n------MENÚ----------")
      print("1. Introducir una nueva hora")
      print("2. Visualizar hora")
      print("3. Crear una hora a partir de una cadena")
      print("4. Terminar")

      #Pedimos al usuario que elija una de las opciones mostradas por pantalla
      opcion = input("Selecciona una opción: ")

      if opcion == "1":
         print("\n Ha seleccionado introducir una hora.")

         #Valores introducidos por el usuario (conversion a int porque input devuelve una cadena de texto)
         #Hacemos uso de try/Except para volver al menu si la cadena introducida es inválida
         try:
            hours = int(input("Introduzca las horas: "))
            minutes = int(input("Introduzca los minutos: "))
            seconds = int(input("Introduzca los segundos: "))
            time_format = input("Introduzca el formato (AM, PM, 24 HOURS): ")

            #Comprobación de hora válida, en caso contrario mensaje de error
            if hora.set_time(hours, minutes, seconds, time_format):
               print("Hora introducida de manera correcta")
            else:
               print("Error. Hora introducida no válida")
         except ValueError:
            print("Error. Debe introducir números enteros para las horas, minutos y segundos.")

      elif opcion == "2":
         print("\n Ha seleccionado mostrar la hora.")

         hora_formateada = show_time(hora)
         print("Hora: ", hora_formateada)


      elif opcion == "3":
         print("\n Vamos a crear una hora desde una cadena.")
         time_str = input("Introduzca una hora (HH:MM:SS FORMATO): ")

         #Objeto Time a partir de la cadena
         new_hour = Time.from_string(time_str)

         # Comprobamos
         if new_hour is not None:
            hora = new_hour
            print("Hora creada correctamente.")
         else:
            print("Error. No se ha podido crear la hora.")

      elif opcion == "4":
         print("\n Saliendo del programa.")
         break

      else:
         print("Opción incorrecta.")


if __name__ == "__main__":
    main()