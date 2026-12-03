import numpy as np
class ListaSecuencial():
    __lista: np.ndarray
    __ultimo: int
    def __init__(self, N = int):
        self.__lista = np.empty(N, dtype=object)
        self.__ultimo = 0
        
    def vacio(self):
        if self.__ultimo == 0:
            return True
    def insertar(self, elemento,indice):
        if indice > self.__ultimo:
            return print(f"No se puede insertar en ese indice, el ultimo elemento esta en el indice {self.__ultimo}")
        else:
            if indice < self.__ultimo:
                while indice <= self.__ultimo:
                    self.__lista[indice+1] = self.__lista[indice]
                    indice += 1
                self.__lista[indice] = elemento
                self.__ultimo += 1
            elif indice == self.__ultimo:
                self.__lista[indice] = elemento
                self.__ultimo += 1
              
    def suprimir(self, indice):
        if indice > self.__ultimo:
            return print(f"No se puede suprimir en ese indice, el ultimo elemento esta en el indice {self.__ultimo}")
        else:
            if indice == self.__ultimo:
                self.__ultimo -= 1
                return self.__lista[indice]
            elif indice < self.__ultimo:
                aux = self.__lista[indice]
                while indice <= self.__ultimo:
                    self.__lista[indice] = self.__lista[indice+1]
                    indice += 1
                self.__ultimo -= 1
                return aux
            
    def recuperar(self, indice):
        if indice > self.__ultimo:
            return print(f"No se puede recuperar en ese indice, el ultimo elemento esta en el indice {self.__ultimo}")
        else:
            return self.__lista[indice]  
    def buscar(self, elemento):
        for i in range(self.__lista):
            if self.__lista[i] == elemento:
                return i
            else:
                return -1
      
    def primerElemento(self):
        if self.vacio():
            return print("La lista esta vacia")
        else:
            return self.__lista[0]
    
    def ultimoElemento(self):
        if self.vacio():
            return print("La lista esta vacia")
        else:
            return self.__lista[self.__ultimo-1]
    
    def siguiente(self,indice):
        if self.vacio:
            return print("La lista esta vacia")
        else:
            if indice > self.__ultimo:
                return print(f"Este indice esta fuera de rango, el ultimo indice es {self.__ultimo}")
            else:
                try:
                    return self.__lista[indice+1]
                except IndexError:
                    return print(f"Este indice esta fuera de rango")
            
    def anterior(self,indice):
        if self.vacio():
            return print("La lista esta vacia")
        else:
            if indice > self.__ultimo:
                return print(f"Este indice esta fuera de rango, el ultimo indice es {self.__ultimo}")
            else:
                try:
                    return self.__lista[indice-1]
                except IndexError:
                    return print(f"Este indice esta fuera de rango")
                
    def recorrer(self):
        for i in range(self.__ultimo-1):
            return print(self.__lista[i])
        
    