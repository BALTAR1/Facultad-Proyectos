class Nodo:
    def __init__(self, dato,frecuencia):
        self.__dato = dato
        self.__frecuencia = frecuencia
        self.__izquierda = None
        self.__derecha = None

    def getDato(self):
        return self.__dato
    
    def setDato(self,dato):
        self.__dato = dato

    def getIzquierda(self):
        return self.__izquierda

    def getDerecha(self):
        return self.__derecha

    def setIzquierda(self, nodo):
        self.__izquierda = nodo

    def setDerecha(self, nodo):
        self.__derecha = nodo

