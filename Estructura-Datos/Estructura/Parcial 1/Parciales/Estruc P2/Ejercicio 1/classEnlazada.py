from classNodo import nodo

class colaEnlazada():
    __primero : nodo
    __ultimo : nodo 
    __actual : nodo 

    def __init__(self):
        self.__primero = None
        self.__ultimo = None 
        self.__actual = None # Esto lo uso para iterar
    
    def vacia(self):
        return self.__primero == None 
    
    def insertar(self,elemento):
        nuevoNodo = nodo(elemento)
        if self.vacia():
            self.__primero = nuevoNodo
            self.__ultimo = nuevoNodo
        else: # Si la lista no esta vacia inserto el nuevo elemento despues del ultimo nodo
            self.__ultimo.setSiguiente(nuevoNodo)
            self.__ultimo = nuevoNodo
            print("Elemento insertado correctamente")
    
    def suprimir(self):
        if self.vacia():
            print("La cola esta vacia")
            return None
        # Obtiene el dato del primer nodo
        elemento = self.__primero.getDato()
        # Avanza el puntero al siguiente nodo (elimina el primero)
        self.__primero = self.__primero.getSiguiente()
        # Si la cola queda vacía después de eliminar, actualiza __ultimo
        if self.__primero == None : 
            self.__ultimo = None
        # Actualiza el puntero actual para iteraciones
        self.__actual = self.__primero
        # Devuelve el elemento eliminado
        return elemento 

