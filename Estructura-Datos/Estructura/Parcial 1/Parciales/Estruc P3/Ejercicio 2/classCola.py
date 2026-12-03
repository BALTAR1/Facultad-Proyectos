from classNodo import nodo 
class colaEnlazada:
    __primero : None 
    __ultimo : None 

    def __init__(self):
        self.__primero = None 
        self.__ultimo = None 
    
    def vacio(self):
        return self.__primero == None 
    
    def insertar(self,elemento):
        nuevoNodo = nodo(elemento)
        if self.vacio():
            self.__primero = nuevoNodo
            self.__ultimo = nuevoNodo 
        else:
            self.__ultimo.setSiguiente(nuevoNodo)
            self.__ultimo = nuevoNodo
    
    def suprimir(self):
        if self.vacio():
            return None 
        elemento = self.__primero.getDato()
        self.__primero = self.__primero.getSiguiente()
        if self.__primero is None : 
            self.__ultimo = None 
        return elemento 