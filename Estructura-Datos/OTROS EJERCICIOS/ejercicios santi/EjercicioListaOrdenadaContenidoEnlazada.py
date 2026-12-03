import numpy as np

class Nodo:
    def __init__(self, valor):
        self.__valor = valor
        self.__siguiente = None

    def get_valor(self):
        return self.__valor

    def set_valor(self, valor):
        self.__valor = valor

    def get_siguiente(self):
        return self.__siguiente

    def set_siguiente(self, siguiente):
        self.__siguiente = siguiente

class ListaEnlazada:
    def __init__(self):
        self.__cabeza = None

    def insertar(self, elemento):
        nuevo_nodo = Nodo(elemento)
        if self.__cabeza is None:
            self.__cabeza = nuevo_nodo
        else:
            actual = self.__cabeza
            anterior = None
            while actual and actual.get_valor() <= elemento:
                anterior = actual
                actual = actual.get_siguiente()
            if anterior is None:
                nuevo_nodo.set_siguiente(self.__cabeza)
                self.__cabeza = nuevo_nodo
            else:
                nuevo_nodo.set_siguiente(actual)
                anterior.set_siguiente(nuevo_nodo)

    def Recorrer(self):
        actual = self.__cabeza
        while actual is not None:
            print(actual.get_valor())
            actual = actual.get_siguiente()

mi_lista = ListaEnlazada()
mi_lista.insertar(2)
mi_lista.insertar(1)
mi_lista.insertar(4)
mi_lista.insertar(3)
mi_lista.insertar(0)
mi_lista.Recorrer()