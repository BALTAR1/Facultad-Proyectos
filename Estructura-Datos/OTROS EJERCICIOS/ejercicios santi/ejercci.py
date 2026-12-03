import numpy as np

class PilaSecuencial:
    def __init__(self, tope=-1, max=8):
        self.__arreglo = np.empty(max, dtype=int)
        self.__tope = tope
        self.__max = max

    def obtenertope(self):
        return self.__tope
    
    def insertar(self, elemento):
        if self.__tope < self.__max - 1:
            self.__tope += 1
            self.__arreglo[self.__tope] = elemento
        else:
            raise IndexError("La pila está llena.")

    def suprimir(self):
        if not self.vacia():
            self.__tope -= 1
        else:
            raise IndexError("La pila está vacía.")

    def recorrer(self):
        if not self.vacia():
            for i in range(self.__tope + 1):
                print(self.__arreglo[i])
        else:
            raise IndexError("La pila está vacía.")

    def vacia(self):
        if self.__tope >= 0:
            return False
        else:
            return True
    
def factorial_iterativo(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    
    pila = PilaSecuencial()
    pila.insertar(1)  # Inicializamos la pila con 1

    resultado = 1

    for i in range(1, n + 1):
        resultado *= pila.obtenertope()  # Multiplicamos por el elemento en la cima de la pila
        pila.insertar(i)  # Insertamos el nuevo valor en la pila

    return resultado

if __name__ == "__main__":
    numero = int(input("Ingrese un número para calcular su factorial: "))
    resultado_factorial = factorial_iterativo(numero)
    print(f"El factorial de {numero} es: {resultado_factorial}")