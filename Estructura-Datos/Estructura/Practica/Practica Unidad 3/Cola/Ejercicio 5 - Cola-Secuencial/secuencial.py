import numpy as np

class Cola:
    def __init__(self, maximo_tamaño=0):
        # Inicializa la cola con un tamaño máximo determinado
        self.__items = np.empty(maximo_tamaño, dtype=int)  # Usamos un arreglo NumPy
        self.__cant = 0  # Contador de elementos en la cola
        self.__pr = 0  # Índice del primer elemento
        self.__ul = 0  # Índice del último elemento
        self.__max = maximo_tamaño  # Tamaño máximo de la cola

    def vacio(self):
        # Verifica si la cola está vacía
        return self.__cant == 0

    def insertar(self, x):
        # Inserta un elemento en la cola si no está llena
        if self.__cant < self.__max:
            self.__items[self.__ul] = x
            self.__ul = (self.__ul + 1) % self.__max
            self.__cant += 1
            return x
        else:
            print('La cola está llena')

    def suprimir(self):
        # Elimina el primer elemento de la cola si no está vacía
        if self.vacio():
            print("La cola está vacía")
            return 0
        else:
            x = self.__items[self.__pr]
            self.__items[self.__pr] = 0  # Se puede poner 0 o algún valor especial para indicar que está vacío
            self.__pr = (self.__pr + 1) % self.__max
            self.__cant -= 1
            return x

    def recorrer(self):
        # Recorre la cola e imprime sus elementos
        if self.vacio():
            print("La cola está vacía")
        else:
            i = self.__pr
            j = 0
            while j < self.__cant:
                print(self.__items[i])
                i = (i + 1) % self.__max
                j += 1
# Ejemplo de uso
cola = Cola(5)

# Inserta elementos en la cola
cola.insertar(1)
cola.insertar(2)
cola.insertar(3)

# Recorre la cola e imprime sus elementos
cola.recorrer()  # Imprime 1, 2 y 3

# Elimina el primer elemento de la cola
cola.suprimir()

# Recorre la cola e imprime sus elementos
cola.recorrer()  # Imprime 2 y 3

# Elimina el elemento 2 de la cola
cola.surpimir(2)

# Recorre la cola e imprime sus elementos
cola.recorrer()  # Imprime 3
