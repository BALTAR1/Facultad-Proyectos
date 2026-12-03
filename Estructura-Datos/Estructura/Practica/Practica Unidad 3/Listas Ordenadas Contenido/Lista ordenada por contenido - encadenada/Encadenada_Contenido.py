class Nodo:
    def __init__(self, valor=None):
        self.valor = valor  # El valor del nodo
        self.siguiente = None  # El puntero al siguiente nodo

class ListaEncadenadaOrdenada:
    def __init__(self):
        self.cabeza = None  # La cabeza de la lista (inicialmente vacía)
        self.cantidad = 0  # Número de elementos en la lista

    def insertar(self, valor):
        """Inserta un valor en la lista de forma ordenada."""
        nuevo_nodo = Nodo(valor)
        
        # Si la lista está vacía o el valor debe ir al principio
        if self.cabeza is None or self.cabeza.valor >= valor:
            nuevo_nodo.siguiente = self.cabeza
            self.cabeza = nuevo_nodo
        else:
            # Si la lista no está vacía, encontrar la posición correcta
            actual = self.cabeza
            while actual.siguiente is not None and actual.siguiente.valor < valor:
                actual = actual.siguiente
            
            # Insertar el nuevo nodo en la posición correcta
            nuevo_nodo.siguiente = actual.siguiente
            actual.siguiente = nuevo_nodo
        
        self.cantidad += 1

    def suprimir(self, valor):
        """Suprime el primer nodo que contiene el valor especificado."""
        if self.cabeza is None:
            raise IndexError("La lista está vacía.")
        
        # Si el valor a suprimir es el primero de la lista
        if self.cabeza.valor == valor:
            self.cabeza = self.cabeza.siguiente
            self.cantidad -= 1
            return valor
        
        # Buscar el valor en la lista
        actual = self.cabeza
        while actual.siguiente is not None and actual.siguiente.valor != valor:
            actual = actual.siguiente
        
        # Si no se encontró el valor
        if actual.siguiente is None:
            raise ValueError(f"El valor {valor} no se encuentra en la lista.")
        
        # Suprimir el nodo
        actual.siguiente = actual.siguiente.siguiente
        self.cantidad -= 1
        return valor

    def recuperar(self, posicion):
        """Recupera el valor en la posición dada."""
        if posicion < 0 or posicion >= self.cantidad:
            raise IndexError("Posición fuera de rango")
        
        actual = self.cabeza
        for _ in range(posicion):
            actual = actual.siguiente
        return actual.valor

    def buscar(self, valor):
        """Busca un valor en la lista y devuelve su posición (si existe)."""
        posicion = 0
        actual = self.cabeza
        while actual is not None:
            if actual.valor == valor:
                return posicion
            actual = actual.siguiente
            posicion += 1
        return -1  # Si no se encuentra el valor

    def recorrer(self):
        """Recorre la lista y muestra los valores."""
        actual = self.cabeza
        while actual is not None:
            print(actual.valor, end=" -> ")
            actual = actual.siguiente
        print("None")

    def primer_elemento(self):
        """Devuelve el primer elemento de la lista."""
        if self.cabeza is None:
            raise IndexError("La lista está vacía")
        return self.cabeza.valor

    def ultimo_elemento(self):
        """Devuelve el último elemento de la lista."""
        if self.cabeza is None:
            raise IndexError("La lista está vacía")
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        return actual.valor
