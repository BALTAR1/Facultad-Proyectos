import numpy as np

class ListaSecuencialOrdenada:
    def __init__(self, tamaño=5):
        self.__lista = np.empty(tamaño, dtype=object)
        self.__tamaño = tamaño
        self.__cantidad = 0 

    def insertar(self, elemento):
        """Inserta el elemento en la posición correcta y mantiene el orden."""
        if self.__cantidad >= self.__tamaño:
            raise IndexError("La lista está llena")
        
        # Encuentra la posición correcta para insertar
        posicion = self.__cantidad
        for i in range(self.__cantidad):
            if self.__lista[i] > elemento:  # Encuentra la posición de inserción ordenada
                posicion = i
                break
        
        # Desplaza los elementos hacia la derecha
        for i in range(self.__cantidad, posicion, -1):
            self.__lista[i] = self.__lista[i - 1]
        
        self.__lista[posicion] = elemento
        self.__cantidad += 1

    def suprimir(self, posicion):
        """Suprime el elemento en la posición dada."""
        if 0 <= posicion < self.__cantidad:
            elemento = self.__lista[posicion]
            for i in range(posicion, self.__cantidad - 1):
                self.__lista[i] = self.__lista[i + 1]
            self.__cantidad -= 1
            return elemento
        else:
            raise IndexError("Posición fuera de rango")

    def recuperar(self, posicion):
        """Recupera el elemento en la posición dada."""
        if 0 <= posicion <= self.__cantidad:
            return self.__lista[posicion]
        else:
            raise IndexError("Posición fuera de rango")

    def buscar(self, elemento):
        """Busca el elemento y devuelve su posición."""
        for i in range(self.__cantidad):
            if self.__lista[i] == elemento:
                return i
        return -1  # Elemento no encontrado

    def primer_elemento(self):
        """Devuelve el primer elemento."""
        if self.__cantidad > 0:
            return self.__lista[0]
        else:
            raise IndexError("La lista está vacía")

    def ultimo_elemento(self):
        """Devuelve el último elemento."""
        if self.__cantidad > 0:
            return self.__lista[self.__cantidad - 1]
        else:
            raise IndexError("La lista está vacía")

    def siguiente(self, posicion):
        """Devuelve la posición siguiente."""
        if 0 <= posicion < self.__cantidad - 1:
            return posicion + 1
        else:
            raise IndexError("No hay siguiente posición")

    def anterior(self, posicion):
        """Devuelve la posición anterior."""
        if 1 <= posicion < self.__cantidad:
            return posicion - 1
        else:
            raise IndexError("No hay posición anterior")

    def recorrer(self):
        """Recorre la lista y muestra los elementos."""
        return [self.__lista[i] for i in range(self.__cantidad)]
