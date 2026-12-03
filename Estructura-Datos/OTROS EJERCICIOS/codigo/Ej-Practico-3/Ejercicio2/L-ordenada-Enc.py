class Nodo:
    def __init__(self, dato=None):
        self.__dato = dato
        self.__sig = None

    def cargar_dato(self, x):
        self.__dato = x

    def cargar_sig(self, s):
        self.__sig = s

    def obtener_dato(self):
        return self.__dato

    def obtener_sig(self):
        return self.__sig


class ListaEncadenadaOrdenada:
    def __init__(self):
        self.__cabeza = None
        self.__longitud = 0

    def insertar(self, elemento):
        nuevo_nodo = Nodo(elemento)

        if self.__cabeza is None or self.__cabeza.obtener_dato() >= elemento:
            # Insertar al inicio de la lista
            nuevo_nodo.cargar_sig(self.__cabeza)
            self.__cabeza = nuevo_nodo
        else:
            # Insertar en la posición correcta
            actual = self.__cabeza
            while actual.obtener_sig() is not None and actual.obtener_sig().obtener_dato() < elemento:
                actual = actual.obtener_sig()
            nuevo_nodo.cargar_sig(actual.obtener_sig())
            actual.cargar_sig(nuevo_nodo)
        
        self.__longitud += 1

    def suprimir(self, elemento):
        if self.__cabeza is None:
            raise ValueError("Lista vacía")

        if self.__cabeza.obtener_dato() == elemento:
            # Eliminar el primer nodo
            eliminado = self.__cabeza.obtener_dato()
            self.__cabeza = self.__cabeza.obtener_sig()
        else:
            # Eliminar en cualquier otra posición
            actual = self.__cabeza
            while actual.obtener_sig() is not None and actual.obtener_sig().obtener_dato() != elemento:
                actual = actual.obtener_sig()
            if actual.obtener_sig() is None:
                raise ValueError("Elemento no encontrado")
            eliminado = actual.obtener_sig().obtener_dato()
            actual.cargar_sig(actual.obtener_sig().obtener_sig())
        self.__longitud -= 1
        print("Elemento suprimido:", eliminado)

    def recuperar(self, posicion):
        if posicion < 0 or posicion >= self.__longitud:
            raise IndexError("Posición fuera de rango")
        
        actual = self.__cabeza
        for _ in range(posicion):
            actual = actual.obtener_sig()
        print("Valor de la posición 1 : ", actual.obtener_dato())

    def buscar(self, elemento):
        actual = self.__cabeza
        posicion = 0
        while actual is not None:
            if actual.obtener_dato() == elemento:
                print("La posición del elemento es :", posicion)
                return posicion
            actual = actual.obtener_sig()
            posicion += 1
        print("Elemento no encontrado")
        return -1

    def primer_elemento(self):
        if self.__cabeza is None:
            raise IndexError("Lista vacía")
        return self.__cabeza.obtener_dato()

    def ultimo_elemento(self):
        if self.__cabeza is None:
            raise IndexError("Lista vacía")
        actual = self.__cabeza
        while actual.obtener_sig() is not None:
            actual = actual.obtener_sig()
        return actual.obtener_dato()

    def siguiente(self, posicion):
        if posicion < 0 or posicion >= self.__longitud - 1:
            raise IndexError("Posición fuera de rango")
        actual = self.__cabeza
        for _ in range(posicion):
            actual = actual.obtener_sig()
        if actual is None or actual.obtener_sig() is None:
            raise IndexError("Posición fuera de rango")
        print("Elemento siguiente al de la posición", posicion, ":", actual.obtener_sig().obtener_dato())

    def anterior(self, posicion):
        if posicion <= 0 or posicion >= self.__longitud:
            raise IndexError("Posición fuera de rango")
        actual = self.__cabeza
        for _ in range(posicion - 1):
            actual = actual.obtener_sig()
        if actual is None:
            raise IndexError("Posición fuera de rango")
        print("Elemento anterior al de la posición", posicion, ":", actual.obtener_dato())

    def recorrer(self):
        actual = self.__cabeza
        while actual is not None:
            print(actual.obtener_dato(), end=" -> ")
            actual = actual.obtener_sig()
        print("None")

    def crear(self):
        self.__cabeza = None
        self.__longitud = 0

    def vacia(self):
        return self.__cabeza is None

    def get_cantidad(self):
        return self.__longitud

    def __str__(self):
        elementos = []
        actual = self.__cabeza
        while actual is not None:
            elementos.append(str(actual.obtener_dato()))
            actual = actual.obtener_sig()
        return ' -> '.join(elementos)


if __name__ == "__main__":
    lista = ListaEncadenadaOrdenada()
    
    lista.insertar(10)  # Inserta 10, la lista es [10]
    lista.insertar(20)  # Inserta 20, la lista es [10 -> 20]
    lista.insertar(30)  # Inserta 30, la lista es [10 -> 20 -> 30]
    lista.insertar(25)  # Inserta 25, la lista es [10 -> 20 -> 25 -> 30]
    lista.insertar(15)  # Inserta 15, la lista es [10 ->
    print(lista)
    print()
    lista.suprimir(10)
    lista.recuperar(1)
    print(lista)
    
    print()

    lista.buscar(30)
    print("Primer elemento:", lista.primer_elemento())
    print("Último elemento:", lista.ultimo_elemento())
    lista.siguiente(1)  # Mostrar el elemento siguiente al de la posición 1
    lista.anterior(1)   # Mostrar el elemento anterior al de la posición 1
    
    print()
    
    print("Recorrido de la lista:")
    lista.recorrer()
    print("Cantidad de elementos:", lista.get_cantidad())
    print("¿La lista está vacía?", lista.vacia())
