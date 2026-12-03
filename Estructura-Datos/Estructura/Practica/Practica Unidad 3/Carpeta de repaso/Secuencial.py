import numpy as np


class listaOsecuencial:
    def __init__(self, tamaño) -> None:
        self.item = np.empty(tamaño,dtype=object)
        self.tamaño = tamaño
        self.contador = 0

    def vacio(self):
        if self.contador == 0:
            return
        
    def insertar(self,x,p):
        if 0 <= p <= self.contador < self.tamaño:
            for i in range(self.contador,p,-1):
                self.item[i] = self.item[i+1]
                self.item[p] = x
                self.contador += 1
        else:
            raise IndexError
        
    def suprimr(self,p):
        if 0 <= p <= self.contador:
            for i in range(self.contador,p,-1):
                self.item[i] = self.item[i-1]
                self.contador -= 1
        else:
            raise IndexError
        
    def recorrer(self):
        if self.vacio():
            return
        else:
            i = 0
            while i < self.contador:
                print(self.item[i])
                i += 1

    def recuperar(self,p):
        if self.vacio():
            return
        else:
            if 0 <= p <= self.contador:
                print(self.item[p-1])
            else:
                raise IndexError
            
    def obtener(self,x):
        if self.vacio():
            return
        else:
            i = 0
            while i < self.contador and self.item[i] != x:
                i += 1
            posicion = i
            print(posicion)
        return
    
    
