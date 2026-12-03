class Nodo:
    def __init__(self, dato=None):
        self.__dato = dato
        self.__sig = None

    def cargar_dato(self, x):
        self.__dato = x

    def cargar_sig(self, s):
        self.__sig = s

    def obtener_dato(self):
        return self.__dato

    def obtener_sig(self):
        return self.__sig


class ColaEncadenada:
    def __init__(self):
        self.__cabeza = None
        self.__ultimo_nodo = None
        self.__cant = 0

    def vacia(self):
        return self.__cant == 0

    def insertar(self, x):
        nuevoNodo = Nodo()
        nuevoNodo.cargar_dato(x)
        nuevoNodo.cargar_sig(None)
        if self.__ultimo_nodo is None:
            self.__cabeza = nuevoNodo
        else:
            self.__ultimo_nodo.cargar_sig(nuevoNodo)
        self.__ultimo_nodo = nuevoNodo
        self.__cant += 1
      

    def suprimir(self):
        if self.vacia():
            print("Cola vacía")
            return None
        else:
            aux = self.__cabeza
            x = self.__cabeza.obtener_dato()
            self.__cabeza = self.__cabeza.obtener_sig()
            self.__cant -= 1
            if self.__cabeza is None:
                self.__ultimo_nodo = None
            del aux
            print("elemento eliminado ",x)
    def recuperar_pr(self):
        return self.__cabeza

    def recorrer(self):
        actual = self.__cabeza
        while actual is not None:
            print(actual.obtener_dato())
            actual = actual.obtener_sig()

if __name__ == '__main__':
    cola = ColaEncadenada()
    cola.insertar(10)
    cola.insertar(20)
    cola.insertar(30)
    print("Cola inicial:")
    cola.recorrer()
    
    cola.suprimir() 
    print("\ncola final:")
    cola.recorrer()
