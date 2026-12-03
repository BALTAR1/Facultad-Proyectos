class Nodo:
    def __init__(self, valor) -> None:
        self.__valor = valor
        self.__siguiente = None

    def get_valor(self):
        return self.__valor

    def set_valor(self, valor):
        self.__valor = valor

    def get_siguiente(self):
        return self.__siguiente

    def set_siguiente(self, nodo):
        self.__siguiente = nodo


class ListaEncadenada:
    def __init__(self) -> None:
        self.__cabeza = None

    def vacio(self):
        return self.__cabeza is None

    def insertar(self, x, p):
        nuevo_nodo = Nodo(x)
        if p == 1:  # Insertar al inicio
            nuevo_nodo.set_siguiente(self.__cabeza)
            self.__cabeza = nuevo_nodo
        else:  # Insertar en una posición específica
            aux = self.__cabeza
            contador = 1
            while aux and contador < p - 1:
                aux = aux.get_siguiente()
                contador += 1
            nuevo_nodo.set_siguiente(aux.get_siguiente())
            aux.set_siguiente(nuevo_nodo)

    def suprimir(self, p):
        if p == 1:  # Eliminar el primer nodo
            self.__cabeza = self.__cabeza.get_siguiente()
        else:  # Eliminar un nodo en una posición específica
            aux = self.__cabeza
            contador = 1
            while aux and contador < p - 1:
                aux = aux.get_siguiente()
                contador += 1
            aux.set_siguiente(aux.get_siguiente().get_siguiente())

    def concatenar(self, lista_dos):
        if self.__cabeza is not None:
            aux = self.__cabeza
            while aux.get_siguiente() is not None:
                aux = aux.get_siguiente()
            aux.set_siguiente(lista_dos.__cabeza)
        else:
            self.__cabeza = lista_dos.__cabeza

    def imprimir(self):
        aux = self.__cabeza
        while aux is not None:
            print(aux.get_valor(), end=" ")
            aux = aux.get_siguiente()
        print()


if __name__ == "__main__":
    lista_uno = ListaEncadenada()
    lista_uno.insertar(1, 1)
    lista_uno.insertar(2, 2)
    lista_uno.insertar(3, 3)

    lista_dos = ListaEncadenada()
    lista_dos.insertar(4, 1)
    lista_dos.insertar(5, 2)
    lista_dos.insertar(6, 3)

    print("Lista 1:")
    lista_uno.imprimir()
    print("Lista 2:")
    lista_dos.imprimir()

    lista_uno.concatenar(lista_dos)
    print("Lista concatenada:")
    lista_uno.imprimir()
