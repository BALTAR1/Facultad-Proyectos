import numpy as np

class ListaSecuencial:
    def __init__(self, tamaño=5):
        self.__lista = np.empty(tamaño, dtype=object)
        self.__tamaño = tamaño
        self.__cantidad = 0 

    def insertar(self, elemento, posicion):
        if 0 <= posicion <= self.__cantidad < self.__tamaño:
            for i in range(self.__cantidad, posicion, -1):
                self.__lista[i] = self.__lista[i - 1]
            self.__lista[posicion] = elemento
            self.__cantidad += 1
        else:
            raise IndexError("Posición fuera de rango o la lista está llena")

    def suprimir(self, posicion):
        if 0 <= posicion < self.__cantidad:
            elemento = self.__lista[posicion]
            for i in range(posicion, self.__cantidad - 1):
                self.__lista[i] = self.__lista[i + 1]
            self.__cantidad -= 1
            print("elemento eliminado",elemento)
        else:
            raise IndexError("Posición fuera de rango")

    def recuperar(self, posicion):
        if 0 <= posicion < self.__cantidad:
            print(self.__lista[posicion]) 
        else:
            raise IndexError("Posición fuera de rango")

    def buscar2(self, elemento):
        i = 0
        encontrado = False 
        while i < self.__cantidad:
            if elemento == self.__lista[i]:
                print("La posición del elemento es:", i)
                encontrado = True  
            i += 1
        if not encontrado:
            print("El elemento no se encuentra en la lista")

    
    def get_cant(self):
        return self.__cantidad
    
    def __str__(self):
        return str(self.__lista[:self.__cantidad])


if __name__=='__main__':
    lista = ListaSecuencial()
    lista.insertar(10, 0)  # Inserta 30 en la posición 0
    lista.insertar(20, 1)  # Inserta 20 en la posición 1
    lista.insertar(30, 2)  # Inserta 30 en la posición 2
    print(lista)  # Debería imprimir: [10, 20, 30]

    lista.recuperar(2) #Dado una posición en la lista, esta función devuelve el valor que está almacenado en esa posición.
    lista.suprimir(1) # Suprimir un elemento a traves de una posicion
    print(lista)  # Debería imprimir: [10, 20, 30]
    lista.buscar2(30) # Buscar un elemento y muestra posicion 
    print("cantidad de elementos:",lista.get_cant())  #cantidad de elementos de la lista
