import numpy as np
class Lista:
    def __init__(self, cant=10):
        self.__Lista=np.empty(cant, dtype=int)
        self.__ult=-1
        self.__cantidad=cant
    
    def Insertar(self, elemento, pos):
        if 1 <= pos and pos <= self.__cantidad + 1:
            if self.__ult == self.__cantidad - 1:
                raise IndexError("La lista está llena y no se puede insertar más elementos")
            # Desplazo elementos
            for i in range(self.__ult, pos - 1, -1):
                self.__Lista[i + 1] = self.__Lista[i]
            # Insertar el nuevo elemento en la posición especificada
            self.__Lista[pos - 1] = elemento
            self.__ult += 1
        else:
            raise IndexError("Índice fuera de rango.")
        
    def Suprimir(self, pos):
        if 1<=pos and pos<=self.__cantidad:
            self.__Lista=np.delete(self.__Lista, pos-1)
            self.__cantidad-=1
        else:
            raise IndexError("Indice fuera de rango.")

    def print(self):
        for i in range(self.__ult +1 ):
            print(self.__Lista[i])

if __name__=="__main__":
    List=Lista()
    List.Insertar(1,1)
    List.Insertar(2,2)
    List.Insertar(3,3)
    List.Insertar(7,4)
    List.print()
            