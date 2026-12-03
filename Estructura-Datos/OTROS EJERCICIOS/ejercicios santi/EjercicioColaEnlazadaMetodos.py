class Nodo:
    def __init__(self, elemento, sig=None):
        self.__elemento=elemento
        self.__siguiente=sig
    
    def getelemento(self):
        return self.__elemento
    def getsig(self):
        return self.__siguiente
    def setsig(self, sig):
        self.__siguiente=sig
    
class ColaEnlazada:
    def __init__(self, cant=0, prim=None, ult=None):
        self.__cant=cant
        self.__primero = prim
        self.__ultimo = ult

    def esta_vacia(self):
        return self.__primero is None

    def insertar(self, elemento):
        nuevo_nodo = Nodo(elemento)
        if self.__cant==0:
            self.__primero = nuevo_nodo
            self.__ultimo = nuevo_nodo
            self.__cant+=1
        else:
            self.__ultimo.setsig(nuevo_nodo)
            self.__ultimo = nuevo_nodo
            self.__cant+=1
    
    def Suprimir(self):
        if not self.Vacia():
            if self.__cant==1:
                self.__primero=None
                self.__ultimo=None
            else:
                self.__primero=self.__primero.getsig()
            self.__cant-=1
        else:
            raise IndexError("La cola está vacía.")
    
    def Recorrer(self):
        if not self.Vacia():
            nodo_actual=self.__primero
            while nodo_actual:
                print(nodo_actual.getelemento())
                nodo_actual=nodo_actual.getsig()
        else:
            raise IndexError("La cola está vacía")


    def Vacia(self):
        if self.__cant==0:
            return True
        else:
            return False

if __name__=="__main__":
    Cola=ColaEnlazada()
    Cola.insertar(1)
    Cola.insertar(2)
    Cola.insertar(5)
    Cola.Suprimir()
    Cola.Recorrer()
