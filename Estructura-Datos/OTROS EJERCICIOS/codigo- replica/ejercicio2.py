import numpy as np

class PilaSecuencial:
    def __init__(self, tope=-1, max=10):  # Aumenté el tamaño de la pila a 10
        self.__arreglo = np.empty(max, dtype=int)
        self.__tope = tope
        self.__max = max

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
        return self.__tope < 0

    def obtener_tope(self):
        if not self.vacia():
            return self.__arreglo[self.__tope]
        else:
            raise IndexError("La pila está vacía.")

    def decimal_a_binario(self, numero):
        if numero == 0:
            return "0"
        
        while numero > 0:
            residuo = numero % 2
            self.insertar(residuo)
            numero = numero // 2
    
        binario = ""
        while not self.vacia():
            binario += str(self.obtener_tope())
            self.suprimir()
        return binario

if __name__ == "__main__":
    Pila = PilaSecuencial()
    numero_decimal = 128                  
    binario = Pila.decimal_a_binario(numero_decimal)
    print(f"El número binario equivalente es: {binario}")
