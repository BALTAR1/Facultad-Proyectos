class NodoMatriz:
    def __init__(self, valor, fila, columna):
        self.__valor = valor       # Atributo privado
        self.__fila = fila         # Atributo privado
        self.__columna = columna   # Atributo privado
        self.__siguiente = None    # Atributo privado

    # Métodos para obtener los atributos privados
    def get_valor(self):
        return self.__valor

    def get_fila(self):
        return self.__fila

    def get_columna(self):
        return self.__columna

    def get_siguiente(self):
        return self.__siguiente

    def set_siguiente(self, nodo):
        self.__siguiente = nodo


class MatrizRala:
    def __init__(self):
        self.__cabeza = None  # Atributo privado

    def insertar(self, valor, fila, columna):
        """Inserta un nuevo nodo con el valor, fila y columna dados."""
        nuevo_nodo = NodoMatriz(valor, fila, columna)
        if not self.__cabeza:
            self.__cabeza = nuevo_nodo
        else:
            aux = self.__cabeza
            while aux.get_siguiente():
                aux = aux.get_siguiente()
            aux.set_siguiente(nuevo_nodo)

    def get_cabeza(self):
        """Devuelve el nodo cabeza de la lista."""
        return self.__cabeza

    def mostrar(self):
        """Muestra los valores almacenados en la matriz."""
        aux = self.__cabeza
        while aux:
            print(f'Valor: {aux.get_valor()}, Fila: {aux.get_fila()}, Columna: {aux.get_columna()}')
            aux = aux.get_siguiente()


def sumar_matrices_misma_posicion(matriz1, matriz2):
    """Suma dos matrices ralas en la misma posición."""
    resultado = MatrizRala()
    
    aux1 = matriz1.get_cabeza()
    aux2 = matriz2.get_cabeza()
    
    # Recorremos ambas listas al mismo tiempo
    while aux1 and aux2:
        # Sumamos los valores en la misma posición
        suma = aux1.get_valor() + aux2.get_valor()
        resultado.insertar(suma, aux1.get_fila(), aux1.get_columna())
        
        # Avanzamos en ambas listas
        aux1 = aux1.get_siguiente()
        aux2 = aux2.get_siguiente()
    
    return resultado


# Ejemplo de uso
if __name__ == "__main__":
    # Crear dos matrices ralas
    matriz1 = MatrizRala()
    matriz1.insertar(1, 0, 0)
    matriz1.insertar(3, 1, 2)
    matriz1.insertar(5, 3, 1)

    matriz2 = MatrizRala()
    matriz2.insertar(2, 0, 0)
    matriz2.insertar(4, 1, 2)
    matriz2.insertar(6, 3, 1)

    # Sumar las matrices
    resultado = sumar_matrices_misma_posicion(matriz1, matriz2)

    # Mostrar el resultado
    resultado.mostrar()
