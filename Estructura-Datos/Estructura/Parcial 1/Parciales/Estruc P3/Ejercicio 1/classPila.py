from classNodo import nodo 
class pilaEnlazada: 
    __cabeza : nodo 

    def __init__(self):
        self.__cabeza = None
    
    def vacio(self):
        return self.__cabeza == None 
    def suprimir(self):
        # Verifica si la pila está vacía antes de intentar eliminar un elemento
        if self.vacio():
            print("La pila esta vacia")  # Mensaje si no hay elementos
            return None 
        # Obtiene el dato del nodo en la cima de la pila
        dato = self.__cabeza.getDato()
        # Actualiza la cabeza para apuntar al siguiente nodo (elimina la cima)
        self.__cabeza = self.__cabeza.getSiguiente()
        return dato  # Devuelve el dato eliminado
