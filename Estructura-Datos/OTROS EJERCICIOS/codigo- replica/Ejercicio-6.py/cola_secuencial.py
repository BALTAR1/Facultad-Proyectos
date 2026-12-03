# cola_secuencial.py

class ColaSecuencial:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__dato = [None] * capacidad
        self.__cabeza = 0
        self.__final = 0
        self.__tamano = 0

    def vacia(self):
        return self.__tamano == 0

    def insertar(self, x):
        if self.__tamano == self.__capacidad:
            raise Exception("Cola llena")
        self.__dato[self.__final] = x
        self.__final = (self.__final + 1) % self.__capacidad
        self.__tamano += 1

    def suprimir(self):
        if self.vacia():
            raise Exception("Cola vacía")
        x = self.__dato[self.__cabeza]
        self.__cabeza = (self.__cabeza + 1) % self.__capacidad
        self.__tamano -= 1
        return x

    def mostrar(self):
        if self.vacia():
            return []
        else:
            return self.__dato[self.__cabeza:self.__final]
