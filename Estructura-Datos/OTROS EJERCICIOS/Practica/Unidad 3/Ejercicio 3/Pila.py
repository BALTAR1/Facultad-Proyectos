import numpy as np  # Importa la librería numpy para manejar arreglos

class Pila:
    __dimension: int   # Variable privada para la dimensión máxima de la pila
    __tope: int        # Variable privada para el índice del tope de la pila
    __lista: np.ndarray  # Arreglo privado para almacenar los elementos de la pila

    def __init__(self):
        self.__lista = np.zeros(10, dtype=int)  # Inicializa el arreglo con 10 ceros
        self.__tope = -1  # Inicializa el tope en -1 (pila vacía)
        self.__dimension = 10  # Establece la dimensión máxima en 10

    def lleno(self):
        return self.__tope == self.__dimension - 1  # Retorna True si la pila está llena

    def insertar(self, x):
        if not self.lleno():  # Si la pila no está llena
            self.__tope += 1  # Incrementa el tope
            self.__lista[self.__tope] = x  # Inserta el elemento en el tope
        else:
            print("Pila Llena")  # Muestra mensaje si la pila está llena

    def Vacio(self):
        return self.__tope == -1  # Retorna True si la pila está vacía

    def Suprimir(self):
        if self.Vacio():  # Si la pila está vacía
            print("Error: Pila Vacia")  # Muestra mensaje de error
            return True  # Retorna True (no es lo ideal, normalmente se retorna None o se lanza excepción)
        else:
            elemento = self.__lista[self.__tope]  # Obtiene el elemento del tope
            self.__tope -= 1  # Decrementa el tope
            return elemento  # Retorna el elemento extraído

    def __iter__(self):
        return self  # Permite iterar sobre la pila

    def __next__(self):
        if self.__tope == -1:  # Si la pila está vacía
            raise StopIteration  # Finaliza la iteración
        else:
            elemento = self.__lista[self.__tope]  # Obtiene el elemento del tope
            self.__tope -= 1  # Decrementa el tope
            return elemento  # Retorna el elemento extraído
