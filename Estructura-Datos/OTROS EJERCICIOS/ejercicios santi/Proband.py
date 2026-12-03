import numpy as np

class Lista:
    def __init__(self, max=5, ul=-1):
        self.__arreglo=np.empty(max)
        self.__max=max
        self.__ul=ul
    
    def Insertar(self, elem):
        if self.__ul==self.__max-1:
            raise IndexError("La lista está llena.")
        else:
            i=self.__ul
            while i>=0 and self.__arreglo[i]>elem:
                self.__arreglo[i+1]=self.__arreglo[i]
                i-=1
            self.__arreglo[i+1]=elem
            self.__ul+=1

    def imprimir(self):
        for i in range(self.__ul+1):
            print(self.__arreglo[i])

if __name__=="__main__":
    List=Lista()
    List.Insertar(1)
    List.Insertar(2)
    List.Insertar(3)
    List.Insertar(7)
    List.imprimir()
            