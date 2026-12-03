import numpy as np

class Lista:
    def __init__(self, max=3, ul=-1):
        self.__arreglo = np.empty(max, dtype=int)
        self.__ult = ul
        self.__max=max

    def insertar(self, elemento):
        if self.__ult==self.__max-1:
            print("Lista llena")
            return
        i = self.__ult
        while i >= 0 and self.__arreglo[i] > elemento:
            self.__arreglo[i + 1] = self.__arreglo[i]
            i -= 1
        self.__arreglo[i + 1] = elemento
        self.__ult += 1
                    
    def Recorrer(self):
        for i in range(self.__ult+1):
            print(self.__arreglo[i])

mi_lista=Lista()
mi_lista.insertar(2)
mi_lista.insertar(1)
mi_lista.insertar(4)
mi_lista.insertar(3)
mi_lista.insertar(0)
mi_lista.Recorrer()