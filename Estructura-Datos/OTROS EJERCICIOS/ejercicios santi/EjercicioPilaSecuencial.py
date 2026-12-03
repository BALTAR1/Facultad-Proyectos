
import numpy as np
class PilaSecuencial:
    def __init__(self, tope=-1, max=5):
        self.__arreglo=np.empty(max)
        self.__tope=tope
        self.__max=max

    def insertar(self, elemento):
        if self.__tope<self.__max-1:
            self.__tope+=1
            self.__arreglo[self.__tope]=elemento
        else:
            raise IndexError("La pila está llena.")
    
    def Suprimir(self):
        if not self.Vacia():
            self.__tope-=1
        else:
            raise IndexError("La pila está vacía.")
    
    def Recorrer(self):
        if not self.Vacia():
            for i in range(self.__tope+1):
                print(self.__arreglo[i])
        else:
            raise IndexError("La pila está vacía.")
    
    def Vacia(self):
        if self.__tope>0:
            return False
        else:
            return True

if __name__=="__main__":
    Pila=PilaSecuencial()
    Pila.insertar(1)
    Pila.insertar(2)
    Pila.Recorrer()
