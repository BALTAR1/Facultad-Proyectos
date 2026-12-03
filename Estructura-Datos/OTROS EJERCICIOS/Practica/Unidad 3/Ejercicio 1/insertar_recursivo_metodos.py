from classNodo import nodo
# --- Pila Secuencial ---
class PilaSecuencial:
    def __init__(self, dimension):
        self.dimension = dimension
        self.tope = -1
        self.arreglo = [None] * dimension

    def esta_vacia(self):
        return self.tope == -1

    def insertar(self, elemento):
        if self.esta_vacia():
            self.tope += 1
            self.arreglo[self.tope] = elemento
        else:
            temp = self.arreglo[self.tope]
            self.tope -= 1
            self.insertar(elemento)
            self.tope += 1
            self.arreglo[self.tope] = temp

# --- Pila Enlazada ---
class PilaEnlazada:
    def __init__(self):
        self.tope = None  # cabeza de la pila

    def esta_vacia(self):
        return self.tope is None

    def insertar(self, elemento):
        if self.esta_vacia():
            nuevo = nodo(elemento)
            self.tope = nuevo
        else:
            temp = self.tope.getDato()
            siguiente = self.tope.getSiguiente()
            self.tope = siguiente
            self.insertar(elemento)
            # Crea un nuevo nodo con el dato que estaba en el tope anterior
            nuevo = nodo(temp)
            # Enlaza el nuevo nodo al tope actual de la pila (restaurando la estructura)
            nuevo.setSiguiente(self.tope)
            # Actualiza el tope de la pila para que apunte al nuevo nodo
            self.tope = nuevo
