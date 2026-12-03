import random

class Nodo:
    def __init__(self, sig=None, dato=None):
        self.__dato=dato
        self.__sig=sig

    def setsig(self, sig):
        self.__sig=sig
    
    def setdato(self, dato):
        self.__dato=dato
    
    def getsig(self):
        return self.__sig
    
class Cola:
    def __init__(self, cant=0, pr=0, ul=0):
        self.__cant=cant
        self.__pr=pr
        self.__ul=ul
    
    def insertar(self, elem):
        nuevo_nodo=Nodo(elem)
        if self.__cant==0:
            self.__pr=nuevo_nodo
            self.__ul=nuevo_nodo
            self.__cant+=1
        else:
            self.__ul.setsig(nuevo_nodo)
            self.__ul=nuevo_nodo
            self.__cant+=1

    def suprimir(self):
        if self.__cant>0:
            self.__pr=self.__pr.getsig()
            self.__cant-=1
        else:
            raise IndexError("Cola vacía")

    def vacia(self):
        if self.__cant==0:
            return True
        else:
            return False

if __name__=="__main__":
    cola=Cola()
    c=0
    reloj=0
    t_simulacion=300
    frecuencia_llegada=10
    tiempo_atencion=15
    cajero_ocupado=False
    while reloj<t_simulacion:
        if random.randint(1, frecuencia_llegada)==1:
            cola.insertar(reloj)
            print(f"Cliente llegó en el minuto:{reloj}")
        
        if not cajero_ocupado:
            if not cola.vacia():
                cliente=cola.suprimir()
                reloj+=tiempo_atencion
                cajero_ocupado=True
                c+=1
        reloj+=1
        if cajero_ocupado:
            cajero_ocupado=False
            reloj+=1
    print (f"Clientes atendidos:{c}")
