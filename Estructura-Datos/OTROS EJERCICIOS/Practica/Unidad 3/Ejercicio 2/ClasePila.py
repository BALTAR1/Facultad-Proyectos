import numpy as np  
class Pila:  
    __dimension: int   # Almacena la dimensión máxima de la pila
    __tope: int        # Indica la posición del último elemento en la pila
    __lista: np.ndarray  # Arreglo que almacena los elementos de la pila
    def __init__(self): 
        self.__lista = np.zeros(10, dtype=int)  # Inicializa el arreglo con 10 ceros
        self.__tope = -1  # Inicializa el tope en -1 (pila vacía)
        self.__dimension = 10  # Establece la dimensión máxima de la pila en 10

    def lleno(self):  # Verifica si la pila está llena
        return self.__tope == self.__dimension - 1  # Retorna True si el tope está en la última posición

    def insertar(self, x):  # Inserta un elemento en la pila
        if not self.lleno():  # Si la pila no está llena
            self.__tope += 1  # Incrementa el tope
            self.__lista[self.__tope] = x  # Asigna el valor x en la posición del tope
        else:
             print("Pila Llena") 
             

    def Vacio(self):  # Verifica si la pila está vacía
        return self.__tope == -1  # Retorna True si el tope es -1

    def Suprimir(self):  # Elimina el elemento en el tope de la pila
        if self.Vacio():  # Si la pila está vacía
            print("Error: Pila Vacia")  # Muestra mensaje de error
            return True  # Retorna True indicando error
        else:
            elemento = self.__lista[self.__tope]  # Obtiene el elemento en el tope
            self.__tope -= 1  # Decrementa el tope
            return elemento  # Retorna el elemento eliminado

    def __iter__(self):  # Permite iterar sobre la pila
        return self  # Retorna el objeto mismo como iterador

    def __next__(self):  # Devuelve el siguiente elemento en la iteración
        if self.__tope == -1:  # Si la pila está vacía
            raise StopIteration  # Finaliza la iteración
        else:
            elemento = self.__lista[self.__tope]
            self.__tope -= 1
            return elemento