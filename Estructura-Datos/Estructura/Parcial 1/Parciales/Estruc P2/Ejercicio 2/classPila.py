from classNodo import nodo

class pilaEnlazada:
    __cabeza: nodo

    def __init__(self):
        self.__cabeza = None

    def vacio(self):
        return self.__cabeza == None

    def insertar(self, elemento):
        nuevoNodo = nodo(elemento)  # Crea nuevo nodo con el elemento
        nuevoNodo.setSiguiente(self.__cabeza)  # El siguiente del nuevo nodo es la cabeza actual
        self.__cabeza = nuevoNodo  # El nuevo nodo pasa a ser la cabeza

    def suprimir(self):
        if self.vacio():
            print("Pila vacía")
            return None
        elemento = self.__cabeza.getDato()  # Guarda el dato
        self.__cabeza = self.__cabeza.getSiguiente()  # Actualiza la cabeza
        return print(elemento)  # Devuelve el dato suprimido

#a) TAD apropiado: Pila (por la propiedad LIFO).