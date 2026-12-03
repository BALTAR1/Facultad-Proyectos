class Nodo:
    def __init__(self, elemento, sig=None):
        self.__elemento=elemento
        self.__sig=sig
    
    def setsig(self, sig):
        self.__sig=sig
    def getsig(self):
        return self.__sig
    def getelemento(self):
        return self.__elemento
    
class PilaEnlazada:
    def __init__(self, cab=None, cant=0, tope=-1):
        self.__cab=cab
        self.__cant=cant
        self.__tope=tope
    
    def insertar(self, elemento):
        nuevo_nodo=Nodo(elemento)
        nuevo_nodo.setsig(self.__cab)
        self.__cab=nuevo_nodo
        self.__cant+=1
        self.__tope+=1

    def Recorrer(self):
        actual=self.__cab
        while actual:
            print(actual.getelemento())
            actual=actual.getsig()
    
    def Suprimir(self):
        if self.__cant!=0:
            self.__cab=self.__cab.getsig()
            self.__tope-=1
        else:
            raise IndexError("Pila vacía.")

if __name__=="__main__":
    Pila=PilaEnlazada()
    Pila.insertar(1)
    Pila.insertar(3)
    Pila.insertar(4)
    Pila.Suprimir()
    Pila.Recorrer()
