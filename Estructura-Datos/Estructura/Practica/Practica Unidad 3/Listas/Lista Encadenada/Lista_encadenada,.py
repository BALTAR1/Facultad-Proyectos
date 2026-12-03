from Nodo import Nodo

class ListaEncadenada:
    """Clase que representa la lista encadenada."""
    def __init__(self):
        # La lista comienza vacía, sin nodos
        self.cabeza = None

    def insertar_elemento(self, nuevo_valor, posicion):
        """Inserta un nuevo valor en la posición dada de la lista."""
        nuevo_nodo = Nodo(nuevo_valor)
        if posicion == 1:
            # Si se quiere insertar en la primera posición, el nuevo nodo apunta al primer nodo actual
            nuevo_nodo.siguiente = self.cabeza
            self.cabeza = nuevo_nodo
        else:
            # Si se quiere insertar en otra posición, se recorre la lista hasta la posición deseada
            nodo_actual = self.cabeza
            contador = 1
            while nodo_actual and contador < posicion - 1:
                nodo_actual = nodo_actual.siguiente
                contador += 1
            if not nodo_actual:
                print("La posición está fuera del rango de la lista")
                return
            # Conecta el nuevo nodo en la posición deseada
            nuevo_nodo.siguiente = nodo_actual.siguiente
            nodo_actual.siguiente = nuevo_nodo

    def eliminar_elemento(self, posicion):
        """Elimina el nodo en la posición dada de la lista."""
        if not self.cabeza:
            print("La lista está vacía, no hay nada que eliminar")
        if posicion == 1:
            # Si se quiere eliminar el primer nodo
            self.cabeza = self.cabeza.siguiente
        else:
            # Se recorre la lista hasta llegar al nodo anterior al que se quiere eliminar
            nodo_actual = self.cabeza
            contador = 1
            while nodo_actual.siguiente and contador < posicion - 1:
                nodo_actual = nodo_actual.siguiente
                contador += 1
            if not nodo_actual.siguiente:
                print("La posición está fuera del rango de la lista")
            # Se conecta el nodo anterior con el siguiente, eliminando así el nodo deseado
            nodo_actual.siguiente = nodo_actual.siguiente.siguiente

    def recuperar_elemento(self, posicion):
        """Recupera el valor del nodo en la posición dada de la lista."""
        nodo_actual = self.cabeza
        contador = 1
        while nodo_actual and contador < posicion:
            nodo_actual = nodo_actual.siguiente
            contador += 1
        if not nodo_actual:
            print("La posición está fuera del rango de la lista")
            return None
        return nodo_actual.valor

    def buscar_elemento(self, valor_buscado):
        """Busca un valor en la lista y devuelve su posición."""
        nodo_actual = self.cabeza
        posicion = 1
        while nodo_actual:
            if nodo_actual.valor == valor_buscado:
                return posicion
            nodo_actual = nodo_actual.siguiente
            posicion += 1
        print("El valor no se encuentra en la lista")
        return -1

    def obtener_primer_elemento(self):
        """Devuelve el primer valor de la lista."""
        if self.cabeza:
            return self.cabeza.valor
        print("La lista está vacía")
        return None

    def obtener_ultimo_elemento(self):
        """Devuelve el último valor de la lista."""
        nodo_actual = self.cabeza
        if not nodo_actual:
            print("La lista está vacía")
            return None
        while nodo_actual.siguiente:
            nodo_actual = nodo_actual.siguiente
        return nodo_actual.valor

    def siguiente_posicion(self, posicion):
        """Devuelve la siguiente posición respecto a la actual."""
        return posicion + 1

    def posicion_anterior(self, posicion):
        """Devuelve la posición anterior respecto a la actual."""
        return posicion - 1

    def recorrer_lista(self):
        """Muestra todos los elementos de la lista uno por uno."""
        nodo_actual = self.cabeza
        while nodo_actual:
            print(nodo_actual.valor, end=" -> ")
            nodo_actual = nodo_actual.siguiente
        print("None")


# Ejemplo de uso:
mi_lista = ListaEncadenada()
mi_lista.insertar_elemento(10, 1)  # Inserta 10 en la primera posición
mi_lista.insertar_elemento(20, 2)  # Inserta 20 en la segunda posición
mi_lista.insertar_elemento(30, 3)  # Inserta 30 en la tercera posición
mi_lista.insertar_elemento(15, 2)  # Inserta 15 en la segunda posición
mi_lista.recorrer_lista()  # Muestra la lista completa
print("Elemento en la posición 2:", mi_lista.recuperar_elemento(2))
print("Posición del elemento 20:", mi_lista.buscar_elemento(20))
mi_lista.eliminar_elemento(2)  # Elimina el elemento en la segunda posición
mi_lista.recorrer_lista()  # Muestra la lista después de la eliminación
