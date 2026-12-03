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
        if self.__tope == self.__capacidad - 1:
            return "La pila está llena, no se puede insertar más elementos"
        else:
            self.__tope += 1
            self.__items[self.__tope] = x
            return x
    
    def suprimir(self, x):
        if self.vacia():
            print("Pila vacía")
            return 0
        else:
            for i in range(self.__tope, -1, -1):
                if self.__items[i] == x:
                    self.__items = np.delete(self.__items, i)
                    self.__tope -= 1
                    return x
            print("Elemento no encontrado")
            return 0

    def mostrar(self):
        if not self.vacia():
            for i in range(self.__tope, -1, -1):
                print(self.__items[i])

if __name__=='__main__':
    pila = PilaSecuencialNP(3)
    pila.insertar(1)
    pila.insertar(2)
    print(pila.llena())
    pila.mostrar()  #[3, 2, 1]
    pila.suprimir(2)  #3
    pila.mostrar()  #[2, 1]

   