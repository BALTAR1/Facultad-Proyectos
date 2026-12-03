from Nodo import Nodo

class Pila:
    def __init__(self):
        self.__cima = None

    def vacia(self):
        return self.__cima is None

    def insertar(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.__cima
        self.__cima = nuevo_nodo

    def suprimir(self):
        if self.vacia():
            raise ValueError("Pila vacía")
        else:
            dato = self.__cima.dato
            self.__cima = self.__cima.siguiente
            return dato

def conversion(numero):
    p = Pila()
    while numero > 0:
        residuo = numero % 2
        p.insertar(residuo)
        numero = numero // 2
    binario = ""
    while not p.vacia():
        binario += str(p.suprimir())
    return binario

numero = 25
binario = conversion(numero)
print('El número decimal en binario es:', binario)