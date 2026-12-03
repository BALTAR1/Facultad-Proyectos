from Nodo import Nodo

class Pila:
    __cima = int
    
    def __init__(self):
        self.__cima = None
        
    def vacio(self):
        if self.__cima is None:
            return
    
    def insertar(self,dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.__cima
        self.__cima = nuevo_nodo
        
    def surpimir(self):
        if self.vacio():
            print('Pila vacia')
        else:
            dato = self.__cima.dato
            self.__cima = self.__cima.siguiente
            return dato
        
    def mostrar(self):
        actual = self.__cima
        while actual:
            print(actual.dato)
            actual = actual.siguiente
            
pila = Pila()
pila.insertar(10)
pila.insertar(20)
pila.insertar(30)
print('Contenidos de la pila: ')
pila.mostrar()

pila.surpimir()
print('Contenido de la pila suprimiendo el tope: ')
pila.mostrar()