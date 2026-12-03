class Nodo:
    """Clase Nodo con propiedades para acceder y modificar datos y siguiente nodo."""
    def __init__(self, dato=None):
        self.dato = dato
        self.sig = None


class ListaEncadenadaOrdenada:
    """Lista encadenada ordenada por contenido."""
    def __init__(self):
        self.cabeza = None
        self.longitud = 0

    def insertar(self, elemento):
        nuevo_nodo = Nodo(elemento)
        if not self.cabeza or self.cabeza.dato >= elemento:
            # Insertar al inicio si esta vacia o el elemento es menor que la cabeza
            nuevo_nodo.sig = self.cabeza
            self.cabeza = nuevo_nodo
        else:
            # Insertar en la posicion correcta
            actual = self.cabeza
            while actual.sig and actual.sig.dato < elemento:
                actual = actual.sig
            nuevo_nodo.sig = actual.sig
            actual.sig = nuevo_nodo
        self.longitud += 1

    def suprimir(self, elemento):
        if not self.cabeza:
            raise ValueError("Lista vacia")
        if self.cabeza.dato == elemento:
            self.cabeza = self.cabeza.sig
        else:
            actual = self.cabeza
            while actual.sig and actual.sig.dato != elemento:
                actual = actual.sig
            if not actual.sig:
                raise ValueError("Elemento no encontrado")
            actual.sig = actual.sig.sig
        self.longitud -= 1

    def recuperar(self, posicion):
        if posicion < 0 or posicion >= self.longitud:
            raise IndexError("Posicion fuera de rango")
        actual = self.cabeza
        for _ in range(posicion):
            actual = actual.sig
        return actual.dato

    def buscar(self, elemento):
        actual = self.cabeza
        posicion = 0
        while actual:
            if actual.dato == elemento:
                return posicion
            actual = actual.sig
            posicion += 1
        return -1

    def primer_elemento(self):
        if not self.cabeza:
            raise IndexError("Lista vacia")
        return self.cabeza.dato

    def ultimo_elemento(self):
        if not self.cabeza:
            raise IndexError("Lista vacia")
        actual = self.cabeza
        while actual.sig:
            actual = actual.sig
        return actual.dato

    def siguiente(self, posicion):
        return self.recuperar(posicion + 1)

    def anterior(self, posicion):
        return self.recuperar(posicion - 1)

    def recorrer(self):
        actual = self.cabeza
        while actual:
            print(actual.dato, end=" -> ")
            actual = actual.sig
        print("None")

    def crear(self):
        self.cabeza = None
        self.longitud = 0

    def vacia(self):
        return self.cabeza is None

    def get_cantidad(self):
        return self.longitud

    def __str__(self):
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(str(actual.dato))
            actual = actual.sig
        return ' -> '.join(elementos)


# Ejemplo de uso
if __name__ == "__main__":
    lista = ListaEncadenadaOrdenada()
    lista.insertar(10)
    lista.insertar(20)
    lista.insertar(30)
    lista.insertar(25)
    lista.insertar(15)
    print(lista)
    lista.suprimir(10)
    print(lista)
    print("Recuperar elemento en posicon 1:", lista.recuperar(1))
    print("Buscar 30:", lista.buscar(30))
    print("Primer elemento:", lista.primer_elemento())
    print("Último elemento:", lista.ultimo_elemento())
    print("Siguiente al elemento en posicion 1:", lista.siguiente(1))
    print("Anterior al elemento en posicion 2:", lista.anterior(2))
    print("Recorrido de la lista:")
    lista.recorrer()
    print("Cantidad de elementos:", lista.get_cantidad())
    print("La lista esta vacia?", lista.vacia())

