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


class ListaEncadenada:
    def __init__(self):  # Inicializa una lista encadenada vacía.
        self.__cabeza = None  # Referencia al primer nodo (privada)
        self.__longitud = 0  # Longitud de la lista (privada)




    def insertar(self, elemento, posicion):  # Inserta un nuevo elemento en la lista en la posición especificada.
        nuevo_nodo = Nodo(elemento)
        if posicion == 0:
            # Insertar al inicio de la lista
            nuevo_nodo.cargar_sig(self.__cabeza)
            self.__cabeza = nuevo_nodo
        else:
            # Insertar en cualquier otra posición
            actual = self.__cabeza
            while posicion > 1 and actual is not None:
                actual = actual.obtener_sig()
                posicion -= 1
            if actual is None:
                raise IndexError("Posición fuera de rango")
            nuevo_nodo.cargar_sig(actual.obtener_sig())
            actual.cargar_sig(nuevo_nodo)
        self.__longitud += 1

    def suprimir(self, posicion):  # Elimina el elemento en la posición especificada.
        if self.__cabeza is None:
            raise IndexError("Lista vacía")

        if posicion == 0:
            # Eliminar el primer nodo
            eliminado = self.__cabeza.obtener_dato()
            self.__cabeza = self.__cabeza.obtener_sig()
        else:
            # Eliminar en cualquier otra posición
            actual = self.__cabeza
            while posicion > 1 and actual is not None:
                actual = actual.obtener_sig()
                posicion -= 1
            if actual is None or actual.obtener_sig() is None:
                raise IndexError("Posición fuera de rango")
            eliminado = actual.obtener_sig().obtener_dato()
            actual.cargar_sig(actual.obtener_sig().obtener_sig())
        self.__longitud -= 1
        print("elemento suprimido :",eliminado)
        

    def recuperar(self, posicion):  # Recupera el valor del elemento en la posición especificada.
        actual = self.__cabeza
        while posicion > 0 and actual is not None:
            actual = actual.obtener_sig()
            posicion -= 1
        if actual is None:
            raise IndexError("Posición fuera de rango")
        print("valor de la posicion :",actual.obtener_dato())  # El valor del elemento en la posición especificada.

    def buscar(self, elemento):  # Busca la posición de un elemento en la lista.
        actual = self.__cabeza
        posicion = 0
        while actual is not None:
            if actual.obtener_dato() == elemento:
                print("la posicion es :",posicion) # La posición del elemento en la lista
            actual = actual.obtener_sig()
            posicion += 1
        return -1  # Retorna -1 si el elemento no se encuentra.

    def primer_elemento(self):  # Devuelve el valor del primer elemento de la lista.
        if self.__cabeza is None:
            raise IndexError("Lista vacía")
        return self.__cabeza.obtener_dato()  # El valor del primer elemento.

    def ultimo_elemento(self):  # Devuelve el valor del último elemento de la lista.
        if self.__cabeza is None:
            raise IndexError("Lista vacía")
        actual = self.__cabeza
        while actual.obtener_sig() is not None:
            actual = actual.obtener_sig()
        return actual.obtener_dato()  # El valor del último elemento.

    def siguiente(self, posicion):  # Devuelve el valor del elemento que sigue al elemento en la posición especificada.
        actual = self.__cabeza
        while posicion > 0 and actual is not None:
            actual = actual.obtener_sig()
            posicion -= 1
        if actual is None or actual.obtener_sig() is None:
            raise IndexError("Posición fuera de rango")
        print("Elemento siguiente al de la posición 1:",actual.obtener_sig().obtener_dato()) # El valor del elemento siguiente.

    def anterior(self, posicion):  # Devuelve el valor del elemento que precede al elemento en la posición especificada.
        if posicion == 0:
            raise IndexError("No hay elemento anterior a la posición 0")
        actual = self.__cabeza
        while posicion > 1 and actual is not None:
            actual = actual.obtener_sig()
            posicion -= 1
        if actual is None or actual.obtener_sig() is None:
            raise IndexError("Posición fuera de rango")
        print("Elemento anterior al de la posición 1: ", actual.obtener_dato())  # El valor del elemento anterior.

    def recorrer(self):
        # Imprime todos los elementos de la lista en orden.
        actual = self.__cabeza
        while actual is not None:
            print(actual.obtener_dato(), end=" -> ")
            actual = actual.obtener_sig()
        print("None")

    def crear(self):
        # Reinicia la lista a su estado vacío.
        self.__cabeza = None
        self.__longitud = 0

    def vacia(self):
        return self.__cabeza is None  # True si la lista está vacía, False en caso contrario.

    def get_cantidad(self):   # Devuelve la longitud de la lista.
        return self.__longitud  # El número de elementos en la lista.

    def __str__(self):  # Devuelve una representación en cadena de la lista.
        elementos = []
        actual = self.__cabeza
        while actual is not None:
            elementos.append(str(actual.obtener_dato()))
            actual = actual.obtener_sig()
        return ' -> '.join(elementos)  # Returns: Una cadena con los valores de los elementos de la lista, separados por " -> ".

if __name__ == "__main__":
    lista = ListaEncadenada()
   
    lista.insertar(10, 0)  # Inserta 10 en la posición 0
    lista.insertar(20, 1)  # Inserta 20 en la posición 1
    lista.insertar(30, 2)  # Inserta 30 en la posición 2
    lista.insertar(40, 1)  # Inserta 40 en la posición 1
    print(lista)

    lista.suprimir(2)
    lista.recuperar(1)
    print(lista)
    lista.buscar(30)
    
    print("Primer elemento:", lista.primer_elemento())
    print("Último elemento:", lista.ultimo_elemento())
    
    lista.siguiente(1) # Mostrar el elemento siguiente al primero
    lista.anterior(1)   # Mostrar el elemento anterior al segundo
    
    print("Recorrido de la lista:", )    # Recorrer la lista
    lista.recorrer()
    print("cantidad de elementos ",lista.get_cantidad())
    print("¿La lista está vacía?", lista.vacia())
   

