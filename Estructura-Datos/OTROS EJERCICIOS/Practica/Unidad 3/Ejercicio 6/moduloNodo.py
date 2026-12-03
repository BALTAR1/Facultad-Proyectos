class nodo:  # Representa un nodo de una lista enlazada
   __dato : object
   __siguiente : object
   
   def __init__(self, dato):
      self.__dato = dato  # Dato almacenado en el nodo
      self.__siguiente = None  # Referencia al siguiente nodo
   
   def getDato(self):
      return self.__dato  # Devuelve el dato del nodo
   
   def getSiguiente(self):
      return self.__siguiente  # Devuelve el siguiente nodo
   
   def setSiguiente(self, siguiente):
      self.__siguiente = siguiente  # Asigna el siguiente nodo