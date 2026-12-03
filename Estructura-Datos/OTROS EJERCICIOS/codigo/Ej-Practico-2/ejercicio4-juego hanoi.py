import numpy as np

class PilaSecuencialNP:
    def __init__(self, capacidad):
        self.__capacidad = capacidad
        self.__items = np.empty(capacidad, dtype=int)
        self.__tope = -1

    def vacia(self):
        return self.__tope == -1

    def insertar(self, x):
        if self.__tope == self.__capacidad - 1:
            return "La pila está llena, no se puede insertar más elementos"
        else:
            self.__tope += 1
            self.__items[self.__tope] = x
            return x

    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return 0
        else:
            x = self.__items[self.__tope]
            self.__tope -= 1
            return x

    def tope(self):
        if self.vacia():
            return None
        else:
            return self.__items[self.__tope]

    def mostrar(self):
        if self.vacia():
            return []
        else:
            return self.__items[:self.__tope+1][::-1]

def hanoi(n):
    # Crear pilas
    pila1 = PilaSecuencialNP(n)
    pila2 = PilaSecuencialNP(n)
    pila3 = PilaSecuencialNP(n)

    # Inicializar pila 1 con discos
    for i in range(n, 0, -1):
        pila1.insertar(i)

    # Mostrar estado inicial
    print("Estado inicial:")
    print("Pila 1:", pila1.mostrar())
    print("Pila 2:", pila2.mostrar())
    print("Pila 3:", pila3.mostrar())

    # Iniciar juego
    jugadas = 0
    while not (pila1.vacia() and pila2.vacia()):
        # Pedir movimiento
        origen = int(input("Ingrese la pila origen (1, 2 o 3): ")) - 1
        destino = int(input("Ingrese la pila destino (1, 2 o 3): ")) - 1

        # Verificar si el movimiento es válido
        if origen == destino:
            print("No se puede mover una pieza a la misma pila")
            continue

        pila_origen = [pila1, pila2, pila3][origen]
        pila_destino = [pila1, pila2, pila3][destino]

        if pila_origen.vacia():
            print("La pila origen está vacía")
            continue

        disco = pila_origen.suprimir()
        if pila_destino.vacia() or disco < pila_destino.tope():
            pila_destino.insertar(disco)
            jugadas += 1
        else:
            print("No se puede apilar un disco más pequeño sobre uno más grande")
            pila_origen.insertar(disco)

        # Mostrar estado actual
        print("Estado actual:")
        print("Pila 1:", pila1.mostrar())
        print("Pila 2:", pila2.mostrar())
        print("Pila 3:", pila3.mostrar())

    # Mostrar resultado final
    print("Juego terminado!")
    print("Número de jugadas:", jugadas)
    print("Número mínimo de jugadas:", 2**n - 1)

if __name__ == "__main__":
    n = int(input("Ingrese el número de discos: "))
    hanoi(n)