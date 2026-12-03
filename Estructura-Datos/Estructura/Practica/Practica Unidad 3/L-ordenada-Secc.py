import numpy as np

class ListaSecuencialOrdenada:
    def __init__(self, tamaño=5):
        self.__lista = np.empty(tamaño, dtype=object)
        self.__tamaño = tamaño
        self.__cantidad = 0 

    def insertar(self, elemento, posicion):
        """Inserta el elemento en la posición dada y mantiene el orden."""
        if 0 <= posicion <= self.__cantidad < self.__tamaño:
            for i in range(self.__cantidad, posicion, -1):
                self.__lista[i] = self.__lista[i - 1]
            self.__lista[posicion] = elemento
            self.__cantidad += 1
        else:
            raise IndexError("Posición fuera de rango o lista llena")

    def suprimir(self, posicion):
        """Suprime el elemento en la posición dada."""
        if 0 <= posicion < self.__cantidad:
            elemento = self.__lista[posicion]
            for i in range(posicion, self.__cantidad, - 1):
                self.__lista[i] = self.__lista[i + 1]
            self.__cantidad -= 1
            return elemento
        else:
            raise IndexError("Posición fuera de rango")

    def recuperar(self, posicion):
        """Recupera el elemento en la posición dada."""
        if 0 <= posicion < self.__cantidad:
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
        for i in range(self.__cantidad):
            print(self.__lista[i])

    def __str__(self):
        return str(self.__lista[:self.__cantidad])

# Ejemplo de uso:
lista = ListaSecuencialOrdenada()
lista.insertar(30, 0)
lista.insertar(40, 1)
lista.insertar(50, 2)
lista.insertar(35, 1)
lista.insertar(20, 0)

print("Lista después de inserciones:", lista)
print("Buscar 30:", lista.buscar(30))
print("Primer elemento:", lista.primer_elemento())
print("Último elemento:", lista.ultimo_elemento())
print("Elemento en la posición 1:", lista.recuperar(1))
print("Siguiente de la posición 1:", lista.siguiente(1))
print("Anterior de la posición 2:", lista.anterior(2))

lista.suprimir(3)
print("Lista después de eliminar posición 3:", lista)
print("Recorrer lista:")
lista.recorrer()
