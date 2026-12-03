import numpy as np
class cola:
    def __init__(self, max, pr=0, ul=0, cant=0):
        self.__arreglo=np.empty(max, dtype=int)
        self.__max=max
        self.__pr=pr
        self.__ul=ul
        self.__cant=cant

    def insertar(self, elemento):
        if self.__cant<self.__max:
            self.__arreglo[self.__ul]=elemento
            self.__ul=(self.__ul+1)%self.__max
            self.__cant+=1
            print("Se insertó correctamente")
        else:
            print("La cola está llena.")
    
    def Suprimir(self):
        if not self.Vacia():
            self.__pr=(self.__pr+1)%self.__max
            self.__cant-=1
        else:
            raise IndexError("Cola vacia.")


    def Recorrer(self):
        i=self.__pr
        for j in range(self.__cant):
            print(self.__arreglo[i])
            i=(i+1)%self.__max

    def Vacia(self):
        if self.__cant>0:
            return False
        else:
            return True

if __name__=="__main__":
    Cola=cola(3)
    Cola.insertar(5)
    Cola.insertar(6)
    Cola.insertar(7)
    Cola.Suprimir()
    Cola.Recorrer()