class Nodo:
    def __init__(self, elemento=None, siguiente=None):
        self.elemento = elemento  # Valor del nodo
        self.siguiente = siguiente  # Enlace al siguiente nodo

class ListaEncadenada:
    def __init__(self):
        self.cab = None  # Cabecera de la lista
        self.cant = 0    # Cantidad de elementos en la lista

    def vacia(self):
        """Evalúa si la lista está vacía."""
        return self.cant == 0

    def insertar(self, X, p):
        """Inserta el elemento X en la posición p de la lista."""
        if p < 1 or p > self.cant + 1:
            raise IndexError("Posición fuera de rango")
        
        nuevo_nodo = Nodo(X)
        
        if p == 1:  # Insertar al inicio
            nuevo_nodo.siguiente = self.cab
            self.cab = nuevo_nodo
        else:  # Insertar en cualquier otra posición
            actual = self.cab
            for _ in range(1, p - 1):
                actual = actual.siguiente
            nuevo_nodo.siguiente = actual.siguiente
            actual.siguiente = nuevo_nodo
        
        self.cant += 1

    def suprimir(self, p):
        """Elimina el elemento en la posición p de la lista."""
        if p < 1 or p > self.cant:
            raise IndexError("Posición fuera de rango")
        
        if p == 1:  # Eliminar el primer elemento
            self.cab = self.cab.siguiente
        else:  # Eliminar en cualquier otra posición
            actual = self.cab
            for _ in range(1, p - 1):
                actual = actual.siguiente
            actual.siguiente = actual.siguiente.siguiente
        
        self.cant -= 1

    def recuperar(self, p):
        """Recupera el elemento en la posición p de la lista."""
        if p < 1 or p > self.cant:
            raise IndexError("Posición fuera de rango")
        
        actual = self.cab
        for _ in range(1, p):
            actual = actual.siguiente
        return actual.elemento

    def buscar(self, X):
        """Localiza el elemento X en la lista y retorna su posición."""
        actual = self.cab
        pos = 1
        while actual is not None:
            if actual.elemento == X:
                return pos
            actual = actual.siguiente
            pos += 1
        return -1  # Retorna -1 si no se encuentra

    def recorrer(self):
        """Recorre todos los elementos de la lista y los imprime."""
        actual = self.cab
        while actual is not None:
            print(actual.elemento, end=" ")
            actual = actual.siguiente
        print()

# Ejemplo de uso
lista = ListaEncadenada()
lista.insertar(10, 1)
lista.insertar(20, 2)
lista.insertar(30, 2)  # Inserta 30 en la posición 2
lista.recorrer()  # Salida: 10 30 20
print(lista.recuperar(2))  # Salida: 30
lista.suprimir(1)  # Elimina el primer elemento
lista.recorrer()  # Salida: 30 20
print(lista.buscar(20))  # Salida: 2