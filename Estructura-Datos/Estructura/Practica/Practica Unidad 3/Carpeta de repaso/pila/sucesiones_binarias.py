import numpy as np

class pila:
    def __init__(self, tamaño) -> None:
        self.item = np.empty(tamaño, dtype=object)
        self.tope = -1
        self.tamaño = tamaño

    def vacio(self):
        return self.tope == -1

    def insertar(self, x):
        if self.tope < self.tamaño - 1:
            self.item[self.tope + 1] = x
            self.tope += 1

    def suprimir(self):
        if self.vacio():
            return None
        else:
            dato = self.item[self.tope]
            self.tope -= 1
            return dato

    def recorrer(self):
        for i in range(self.tope, -1, -1):
            print(self.item[i], end="")

    def sucesiones(self, decimal):
        while decimal > 0:
            resto = decimal % 2
            self.insertar(resto)
            decimal //= 2
        return self

if __name__ == "__main__":
    p = pila(10)  # Ajusta el tamaño de la pila según sea necesario
    p.sucesiones(15)
    print("El numero binario es: ", end="")
    p.recorrer()