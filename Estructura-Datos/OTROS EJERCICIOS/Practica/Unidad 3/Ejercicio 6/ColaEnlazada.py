from moduloNodo import nodo  # Importa la clase nodo para usar en la cola

class Cola():  # Implementa una cola enlazada
   __primero : nodo
   __ultimo : nodo
   __actual : nodo

   def __init__(self):
      self.__primero = None  # Apunta al primer nodo de la cola
      self.__actual = None   # Apunta al nodo actual para iterar
      self.__ultimo = None   # Apunta al último nodo de la cola
   
   def vacio(self):
      return self.__primero == None  # Devuelve True si la cola está vacía

   def insertar(self, elemento):
      nuevo = nodo(elemento)  # Crea un nuevo nodo con el elemento
      if self.__primero == None:
         self.__primero = nuevo  # Si la cola está vacía, el nuevo nodo es el primero
         self.__ultimo = nuevo   # y también el último
         self.__actual = nuevo
      else: 
         self.__ultimo.setSiguiente(nuevo)  # Enlaza el nuevo nodo al final
         self.__ultimo = nuevo              # Actualiza el último nodo
   
   def suprimir(self):
      if self.vacio():
         print("Cola vacia")  # No hay elementos para eliminar
      else:
         elemento = self.__primero.getDato()  # Obtiene el dato del primer nodo
         self.__primero = self.__primero.getSiguiente()  # Avanza el primer nodo
         self.__actual = self.__primero
         return elemento  # Devuelve el dato eliminado
      
   def __iter__(self):
      return self  # Permite iterar sobre la cola
   
   def __next__(self):
      if self.__actual == None:
         self.__actual = self.__primero
         raise StopIteration  # Termina la iteración
      else:
         elemento = self.__actual.getDato()
         self.__actual = self.__actual.getSiguiente()
         return elemento  # Devuelve el siguiente elemento