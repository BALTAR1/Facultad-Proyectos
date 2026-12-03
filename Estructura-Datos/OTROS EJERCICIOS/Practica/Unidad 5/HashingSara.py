import numpy as np
import random
#from FuncionesTransformacion import*

class Nodo:
    __dato = None
    __siguiente = None
    def _init_(self,dato=None):
        self.__dato = dato
        self.__siguiente = None
        
    def setSiguiente(self,siguiente):
        self.__siguiente = siguiente
        
    def getSiguiente(self):
        return self.__siguiente
    
    def getDato(self):
        return self.__dato
    
class HashingEncadenado:
    __arreglo: np.ndarray
    __tamanio: int
    __arregloCont: int
    
    def _init_(self,tamanio):
        self.__arreglo = np.empty(tamanio,dtype=Nodo)
        self.__tamanio = tamanio
        self.__arregloCont = np.empty(tamanio,dtype=int)
        for i in range(self.__tamanio):
            self.__arregloCont[i] = 0
        
    def HashingDivision(self,clave):
        return int(clave) % self.__tamanio   #METODO DE DIVISION PARA OBTENER INDICE DONDE SE GUARDARA EL DOCUMENTO EN EL ARREGLO
        
    def HashingPlegado(self, clave):
        strclave = str(clave)
        xlon = len(strclave)
        if xlon != 1:
            xcant = xlon // 2 #se divide por la mitad la longitud de la clave
            xclave = int(strclave[0:xcant]) + int(strclave[xcant:]) #se obtiene una nueva clave sumando ambas mitades de la clave
            return self.HashingDivision(xclave) #me aseguro que la posicion este dentro de la tabla
        else:
            return self.HashingDivision(clave)
        
    def Insertar(self,clave):
        indice = self.HashingPlegado(clave)
        nodo = Nodo(clave)
        if self.__arreglo[indice] == None:
            self.__arreglo[indice] = nodo
            print("Elemento ingresado La Posicion: ",indice," ",self.__arreglo[indice].getDato())
        else:
            nodo.setSiguiente(self.__arreglo[indice])
            self.__arreglo[indice] = nodo 
            self.__arregloCont[indice] += 1
            print("Elemento ingresado La Posicion: ",indice," ",self.__arreglo[indice].getDato())
        
    
    def Buscar(self,clave):
        indice = self.HashingPlegado(clave)
        while self.__arreglo[indice] != None:
            if self.__arreglo[indice].getDato() == clave:
                print(f"El dato {clave} fue encontrado ")
                return True
            else:
                self._arreglo[indice]=self._arreglo[indice].getSiguiente()
        return False
            
    def Mostrar(self):        #MOSTRAR HECHO CON LA PROFE SARA
        i = 0
        while i <= self.__tamanio-1:
            print("EL VALOR DE I EN EL PRIMER WHILE ES: ",i)
            input()
            band = True
            cont = 0
            print("Claves en la posición : ",i)
            while self.__arreglo[i] != None and band == True:
                cont += 1
                print(f"{self.__arreglo[i].getDato()} - ",end="")
                self._arreglo[i]=self._arreglo[i].getSiguiente()
                if self.__arreglo[i] == None:
                    band = False
            print("EN LA POSICION",i,"HAY",cont,"COLISIONES")    
            i += 1
            
    def Mostrar2(self):                     #MOSTRAR HECHO POR MI
        i = 0
        while i < self.__tamanio:
            if self.__arreglo[i] != None:
                auxiliar = self.__arreglo[i]
                print("Claves en la posicion: ",i)
                while auxiliar != None:
                    print(f"{auxiliar.getDato()} - ",end="")
                    auxiliar = auxiliar.getSiguiente()
                print("None")
            i += 1
            
if __name__ == "_main_":
    claves = int(input("Cantidad de claves: "))
    colisiones = int(input("Colisiones permitidas: "))
    tamanio = int(claves/colisiones)
    tabla = HashingEncadenado(tamanio)
    "Este codigo es para que no se repitan los numeros aleatorio"
    miLista = []
    cont = 0
 
    band=True
    while band:
     numero = random.randint(1,100)
     if numero not in miLista:
        miLista.append(numero)        
        cont += 1
        if cont==100:
           band=False 
     
    '''print(miLista)
    for i in range(claves):
        tabla.Insertar(random.randint(1,100))
    tabla.Buscar(7)'''
    rango=len(miLista)
    for i in range(rango):
        tabla.Insertar(miLista[i])
    #tabla.Mostrar()
    tabla.Mostrar2()