import numpy as np

class ListaSecuencialOrdenada:
    def __init__(self, tamaño=5):
        self.__lista = np.empty(tamaño, dtype=object)
        self.__tamaño = tamaño
        self.__cantidad = 0 

    def insertar(self, elemento, posicion):
        if 0 <= posicion <= self.__cantidad < self.__tamaño:
            # Insertar el elemento en la posición dada
            for i in range(self.__cantidad, posicion, -1):
                self.__lista[i] = self.__lista[i - 1]
            self.__lista[posicion] = elemento
            self.__cantidad += 1
            
            # Reordenar la lista si es necesario
            #self.ordenar()
        else:
            raise IndexError("Posición fuera de rango o la lista está llena")

    """def ordenar(self):
        # Ordena los elementos de la lista para mantener el orden ascendente
        for i in range(self.__cantidad - 1):  #recorre hasta el penultimo numero
            for j in range(i + 1, self.__cantidad): # recorre los numeros despues del i
                if self.__lista[i] > self.__lista[j]: #compara cual es mayor
                    self.__lista[i], self.__lista[j] = self.__lista[j], self.__lista[i]   #intercambia posiciones"""

    def suprimir(self, posicion):
        if 0 <= posicion < self.__cantidad:
            elemento = self.__lista[posicion]
            for i in range(posicion, self.__cantidad - 1):
                self.__lista[i] = self.__lista[i + 1]
            self.__cantidad -= 1
            print("elemento eliminado",elemento)
        else:
            raise IndexError("Posición fuera de rango")

    
    def buscar(self,elemento):
        i=0
        band= False
        while i<self.__cantidad:
            if self.__lista[i]== elemento:
                print("la posicion del elemento es ", i)
                band=True            
            i+=1
            

    def recuperar(self, posicion):
        if 0 <= posicion < self.__cantidad:
            return self.__lista[posicion]
        else:
            raise IndexError("Posición fuera de rango")

    def longitud(self):
        return self.__cantidad

    def __str__(self):
        return str(self.__lista[:self.__cantidad])

# Ejemplo de uso:
lista = ListaSecuencialOrdenada()

# Insertar elementos con la posición dada
lista.insertar(30, 0)  # Inserta 30 en la posición 0
lista.insertar(40, 1)  # Inserta 40 en la posición 1
lista.insertar(50, 2)  # Inserta 50 en la posición 2
lista.insertar(35, 1)  # Inserta 35 en la posición 1, luego ordena
lista.insertar(20, 0)
#lista.insertar(45, 3)  #lista llena

print("Lista después de inserciones:", lista) 

lista.buscar(30) # Buscar un elemento
print("elemento recuperado ",lista.recuperar(1)) # Recuperar un elemento por posición
lista.suprimir(3) # Suprimir un elemento
#print("Longitud ", lista.longitud())  # Longitud de la lista
print(lista)  # Debería imprimir: [20, 30, 35, 50]
