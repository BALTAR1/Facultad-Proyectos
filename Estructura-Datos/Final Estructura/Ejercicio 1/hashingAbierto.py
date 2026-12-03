import numpy as np
    
class Hashing:
    __M: int
    __tabla:list
    
    def __init__(self,M):
        self.__M = M
        self.__tabla = [None] * M
        
    def hash(self,clave):
        return clave % self.__M
    
    def insertar(self,clave):
        indice = self.hash(clave)
        if self.__tabla[indice] == None:
            self.__tabla[indice] = clave
        else:
            i = 1
            while self.__tabla[(indice + i) % self.__M] != None:
                i += 1
            self.__tabla[(indice + i) % self.__M] = clave
            
    def buscar(self,clave):
        indice = self.hash(clave)
        if self.__tabla[indice] == clave:
            return print(f"El DNI: {clave} esta en la posicion:{indice}")
        else:
            i = 1
            while self.__tabla[(indice + i) % self.__M] != clave:
                i += 1
            return print(f"El DNI: {clave} esta en la posicion: {(indice + i) % self.__M} y coliciono {i} veces")
    
    def mostrar(self):
        return self.__tabla