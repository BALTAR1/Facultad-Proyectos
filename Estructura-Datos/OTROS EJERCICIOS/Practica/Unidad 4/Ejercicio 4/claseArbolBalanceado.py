from ArbolBalanceadoNodo import Nodo

class ArbolBalanceado:
    def __init__(self):
        self.__raiz = None
        self.__altura = 0
    def crear(self, dato):
        nodo = Nodo(dato)
        if self.__raiz == None:
            self.__raiz = nodo
            self.__altura = 1
        else:
            self.__insertar(nodo, dato)
    
    def insertar(self, nodo,dato):
        