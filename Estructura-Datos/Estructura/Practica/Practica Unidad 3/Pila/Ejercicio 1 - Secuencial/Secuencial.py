#Implementar el TDA  Pila, con sus operaciones abstractas en representacion Secuencial
import numpy as np

class Pila:
    __cant = int
    __tope = int
    __items = int
    
    def __init__(self, cant = 0):
        self.__cant = cant
        self.__tope = -1
        self.__items = np.empty(cant,dtype=int)
        
    def vacia(self):
        return self.__tope == -1
    
    def insertar(self,x):
        if self.__tope < self.__cant -1:
            self.__tope += 1
            self.__items[self.__tope] = x
            return x
        else:
            return 0
        
    def suprimir(self):
        if self.vacia():
            print('La pila esta vacia')
            return 0
        else:
            x = self.__items[self.__tope]
            self.__tope -= 1
            return x
        
    def mostrar(self):
        if not self.vacia():
            for i in range(self.__tope, - 1, -1):
                print (f"indice {i} = {self.__items[i]}")

def main():
    pila = Pila(5)
    
    pila.insertar(1)
    pila.insertar(2)
    pila.insertar(3)
    pila.insertar(4)

    print('El contenido de la pila despues de insertar 10 y 20 es: ')
    pila.mostrar()
    
    pila.suprimir()
    print('Contenido de la pila despues de suprimir el tope: ')
    pila.mostrar()
    
if __name__ == '__main__':
    main()
    