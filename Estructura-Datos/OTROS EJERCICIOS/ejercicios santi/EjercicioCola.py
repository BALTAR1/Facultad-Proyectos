import numpy as np
import random
class cola:
    def __init__(self, max, pr=0, ul=0, cant=0, n=0):
        self.__arreglo=np.empty(max)
        self.__max=max
        self.__pr=pr
        self.__ul=ul
        self.__cant=cant
        self.__n=n
    
    def insertar(self, elemento):
        if self.__cant<self.__max:
            self.__arreglo[self.__ul]=elemento
            self.__ul=(self.__ul+1)%self.__max
            self.__cant+=1
            print("Cliente llegó a la cola.")
        else:
            print("La cola está llena.")
    
    def atender(self):
        if self.__cant>0:
            self.__pr=(self.__pr+1)%self.__max
            self.__cant-=1
            print("El cajero atendió al cliente.")
            return True
        else:
            print("La cola está vacía.")
            return False
    
if __name__=="__main__":
    max=int(input("Ingrese la cantidad de gente máxima que puede haber en la cola"))
    Co=cola(max)
    tiempo_actual=0
    tiempo_espera=0
    cajero_libre=True
    while tiempo_actual<60:
        tiempo_llegada=random.uniform(0, 2)
        tiempo_atencion=5
        tiempo_actual+=tiempo_llegada
        if cajero_libre:
            Co.insertar
            
        Co.atender

