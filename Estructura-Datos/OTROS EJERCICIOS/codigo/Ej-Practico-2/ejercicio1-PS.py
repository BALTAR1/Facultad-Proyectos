import numpy as np

class PilaSecuencialNP:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__items = np.empty(capacidad, dtype=int)
        self.__tope = -1

    def vacia(self):
        return self.__tope == -1
    
    def llena(self):
        return self.__tope == self.__capacidad - 1   #si devuelve false es porq no esta llena
    
    def insertar(self, x):
        if self.llena():
            return "La pila está llena, no se puede insertar más elementos"
        else:
            self.__tope += 1
            self.__items[self.__tope] = x
            return x
    
    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return 0
        else:
            elemento = self.__items[self.__tope]  # Guardamos el elemento que está en el tope
            self.__tope -= 1  # Reducimos el tope para "eliminar" el último elemento
            return elemento  # Retornamos el elemento que se eliminó


    def mostrar(self):
        if self.vacia():
            print("pila vacia")
        else:
            for i in range(self.__tope, -1, -1):
                print(self.__items[i])

if __name__=='__main__':
    pila = PilaSecuencialNP(5)
    print("pila inicial")
    pila.insertar(1)
    pila.insertar(2)
    pila.insertar(3) 
    pila.insertar(6)
    pila.insertar(7)
    print("pila final",pila.mostrar())

    print("elemento eliminado",pila.suprimir())  #3
    pila.mostrar()  #[2, 1]
    print(pila.llena())
   