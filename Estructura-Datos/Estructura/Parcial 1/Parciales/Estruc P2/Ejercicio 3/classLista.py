from classNodo import nodo 
class listaEnlazada:
    __cabeza : nodo

    def __init__(self):
        self.__cabeza = None

    def insertar(self,elemento):
        nuevoNodo = nodo(elemento)
        if self.__cabeza == None:
            self.__cabeza = nuevoNodo
        else:
            # Si la lista no está vacía, comenzamos desde la cabeza
            actual = self.__cabeza
            # Recorremos la lista hasta llegar al último nodo (donde el siguiente es None)
            while actual.getSiguiente() != None:
                actual = actual.getSiguiente()
            # Una vez en el último nodo, enlazamos el nuevo nodo al final
            actual.setSiguiente(nuevoNodo)
    
    def elemento_anterior(self,elemento):
        """
        Busca el elemento anterior a aquel cuyo dato es igual a elem.
        Devuelve el dato anterior, o None si no existe.
        """
        actual = self.__cabeza
        anterior = None 
        # Recorre la lista buscando el nodo con el dato igual a 'elemento'
        while actual is not None:
            if actual.getDato() == elemento:
                # Si hay un nodo anterior, retorna None (esto parece un error de lógica)
                if anterior is not None: 
                    return None 
                else:
                    # Si no hay anterior, retorna el dato del anterior (que sería None)
                    return anterior.getDato()
            anterior = actual
            actual = actual.getSiguiente()
        # Si no se encuentra el elemento, retorna None
        return None

