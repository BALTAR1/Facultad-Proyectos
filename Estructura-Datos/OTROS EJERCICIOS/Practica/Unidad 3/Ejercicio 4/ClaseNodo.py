"""
ClaseNodo.py
Define la clase nodo, que representa un elemento de una estructura enlazada.
Cada nodo almacena un dato y una referencia al siguiente nodo.
"""

class nodo:
   __dato : object         # Atributo privado para almacenar el dato del nodo
   __siguiente : object    # Atributo privado para apuntar al siguiente nodo
   
   def __init__(self, dato):
      """Inicializa el nodo con un dato y sin siguiente."""
      self.__dato = dato           # Inicializa el dato del nodo
      self.__siguiente = None      # Inicializa el siguiente nodo como None
   
   def getDato(self):
      """Devuelve el dato almacenado en el nodo."""
      return self.__dato
   
   def getSiguiente(self):
      """Devuelve el nodo siguiente."""
      return self.__siguiente
   
   def setSiguiente(self, siguiente):
      """Asigna el nodo siguiente."""
      self.__siguiente = siguiente