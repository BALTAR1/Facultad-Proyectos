"""
ClasePila.py
Implementa una pila enlazada usando la clase nodo. Permite insertar y eliminar elementos,
verificar si está vacía o llena, y soporta iteración para recorrer los elementos.
El tope máximo está fijado en 4 (para el juego de las Torres de Hanoi).
"""

from ClaseNodo import nodo

class pilaEnlazada:
   __cabeza : nodo        # Referencia al nodo superior de la pila
   __tope : int           # Contador de elementos en la pila
   __siguiente : nodo     # Nodo auxiliar para iteraciones
   
   def __init__(self, tope = 0):
      """Inicializa la pila vacía y el tope en 0."""
      self.__tope = tope
      self.__cabeza = None
      self.__siguiente = None
   
   def vacia(self):
      """Verifica si la pila está vacía."""
      return self.__cabeza == None
   
   def insertar(self, elemento):
      """Inserta un elemento en la pila."""
      nuevoNodo = nodo(elemento)     # Crea un nuevo nodo con el elemento
      nuevoNodo.setSiguiente(self.__cabeza) # Apunta al anterior cabeza
      self.__cabeza = nuevoNodo      # Actualiza la cabeza de la pila
      self.__siguiente = nuevoNodo   # Actualiza el auxiliar
      self.__tope += 1               # Incrementa el contador
   
   def suprimir(self):
      """Elimina y devuelve el elemento en el tope de la pila."""
      if self.__cabeza == None:      # Si la pila está vacía
         elemento = None
      else:
         elemento = self.__cabeza.getDato() # Obtiene el dato del nodo cabeza
         self.__cabeza = self.__cabeza.getSiguiente() # Elimina el nodo cabeza
         self.__siguiente = self.__cabeza
         self.__tope -= 1            # Decrementa el contador
      return elemento                # Devuelve el elemento eliminado
   
   def llena(self):
      """Verifica si la pila está llena (máx 4 elementos)."""
      return self.__tope == 4        # Verifica si la pila está llena (máx 4 elementos)
   
   def __iter__(self):
      """Permite iterar sobre la pila."""
      return self                    # Permite iterar sobre la pila
   
   def __next__(self):
      """Implementación del iterador para recorrer la pila."""
      if self.__siguiente == None:
         if self.__cabeza != None:
            self.__siguiente = self.__cabeza
         raise StopIteration
      else:
         elemento = self.__siguiente.getDato()
         self.__siguiente = self.__siguiente.getSiguiente()
         return elemento