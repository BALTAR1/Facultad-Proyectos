# Representación secuencial
class ColaSecuencial:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__items = [None] * capacidad
        self.__cabeza = 0
        self.__final = 0
        self.__tamano = 0

    def vacia(self):
        return self.__tamano == 0

    def insertar(self, x):
        if self.__tamano == self.__capacidad:
            raise Exception("Cola llena")
        self.__items[self.__final] = x
        self.__final = (self.__final + 1) % self.__capacidad
        self.__tamano += 1

    def suprimir(self):
        if self.vacia():
            raise Exception("Cola vacía")
        x = self.__items[self.__cabeza]
        self.__cabeza = (self.__cabeza + 1) % self.__capacidad
        self.__tamano -= 1
        return x

    def mostrar(self):
        if self.vacia():
            return []
        else:
            return self.__items[self.__cabeza:self.__final]

# Representación cadenada
class Nodo:
    def __init__(self, x):
        self.__item = x
        self.__siguiente = None

class ColaCadenada:
    def __init__(self):
        self.__cabeza = None
        self.__final = None
        self.__tamano = 0

    def vacia(self):
        return self.__tamano == 0

    def insertar(self, x):
        nodo = Nodo(x)
        if self.vacia():
            self.__cabeza = nodo
            self.__final = nodo
        else:
            self.__final.__siguiente = nodo
            self.__final = nodo
        self.__tamano += 1

    def suprimir(self):
        if self.vacia():
            raise Exception("Cola vacía")
        x = self.__cabeza.__item
        self.__frente = self.__cabeza.__siguiente
        if self.vacia():
            self.__final = None
        self.__tamano -= 1
        return x

    def mostrar(self):
        if self.vacia():
            return []
        else:
            nodo = self.__cabeza
            cola = []
            while nodo:
                cola.append(nodo.__item)
                nodo = nodo.__siguiente
            return cola