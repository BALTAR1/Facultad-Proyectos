from classNodo import nodo

class Pila:
    __cabeza : nodo
    __tope : int
    __maxtope : int 

    def __init__(self, tope=0, maxtope=1000):
        self.__cabeza = None
        self.__tope = tope 
        self.__maxtope = maxtope
        
    def vacia(self):
        return self.__cabeza == None 
    
    def insertar(self, elemento):
        # Corregido: no hay self.__pila
        if not self.pila_llena():
            nuevoNodo = nodo(elemento)
            nuevoNodo.setSiguiente(self.__cabeza)
            self.__cabeza = nuevoNodo
            self.__tope += 1
        else:
            print("Pila llena")
    
    def pila_llena(self):
        return self.__tope == self.__maxtope
    
    def suprimir(self):
        # Corregido: debe ser vacia(), no vacio()
        if self.vacia():
            return None
        dato = self.__cabeza.getDato()
        self.__cabeza = self.__cabeza.getSiguiente()
        self.__tope -= 1
        return dato
    
    def cantidad(self):
        return self.__tope