class Nodo:
    def __init__(self, dato):
        self.__dato = dato
        self.__siguiente = None

class PilaEncadenada:
    def __init__(self):
        self.__tope = None

    def vacia(self):
        return self.__tope is None
    
    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        nuevo_nodo._Nodo__siguiente = self.__tope  
        self.__tope = nuevo_nodo
        return x
    
    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return None
        else:
            dato = self.__tope._Nodo__dato 
            self.__tope = self.__tope._Nodo__siguiente
            return dato
        
    def mostrar(self):
        if not self.vacia():
            actual = self.__tope
            while actual is not None:
                print(actual._Nodo__dato) 
                actual = actual._Nodo__siguiente

if __name__=='__main__':
    pila = PilaEncadenada()
    pila.insertar(1)
    pila.insertar(2)
    pila.insertar(3)
    pila.mostrar()  # Muestra: 3, 2, 1
    pila.suprimir()  # Elimina 3
    pila.mostrar()  # Muestra: 2, 1
