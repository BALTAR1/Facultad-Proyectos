from classNodo import nodo 

class Pila:
   __cabeza : nodo 
   __tope : int
   __max_tope : int

   def __init__(self,tope=0,max_tope=10):
      self.__cabeza = None 
      self.__tope = tope 
      self.__max_tope = max_tope

   def vacia(self):
      return self.__cabeza == None 
   
   def insertar(self,elemento):
    if not self.pila_llena():
      nuevoNodo = nodo(elemento)
      nuevoNodo.setSiguiente(self.__cabeza)
      self.__cabeza = nuevoNodo
      self.__tope += 1
    else:
       print("Pila llena")
    
   def pila_llena(self):
      return self.__tope == self.__max_tope
      

