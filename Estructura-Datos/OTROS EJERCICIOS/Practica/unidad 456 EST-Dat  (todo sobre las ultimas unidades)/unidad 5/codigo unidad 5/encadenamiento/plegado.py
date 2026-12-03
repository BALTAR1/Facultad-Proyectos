import numpy as np
import random
class Nodo:
    def __init__(self):
        self.__clave = None
        self.__sig = None
        
    def setClave(self, clave):
        self.__clave = clave
        
    def setSig(self, sig):
        self.__sig = sig
        
    def getClave(self):
        return self.__clave 
    
    def getSig(self):
        return self.__sig

class TablaHashing:
    def __init__(self, cant=0):
        self.__cant = cant
        self.__arreglo = np.full(cant, None)
    
    """def funcion_hash(self, clave):  # Método plegado
        clave_str = str(clave)
        partes = [int(clave_str[i:i+2]) for i in range(0, len(clave_str), 2)]
        return sum(partes) % self.__cant
        """
    def funcion_hash(self,clave):
        return clave % self.__cant   #metodo de la division  

    def insertar(self, clave):
        indice = self.funcion_hash(clave)
        nuevo = Nodo()
        nuevo.setClave(clave)

        if self.__arreglo[indice] is None:
            self.__arreglo[indice] = nuevo
        else:
            nodo_actual = self.__arreglo[indice]
            while nodo_actual.getSig() is not None:
                nodo_actual = nodo_actual.getSig()
            nodo_actual.setSig(nuevo)
    
    def Buscar(self, clave):
        indice = self.funcion_hash(clave)
        nodo_actual = self.__arreglo[indice]
        pasos = 0  # Contador de pasos
        while nodo_actual is not None:  # Revisamos mientras haya nodos
            pasos += 1  # Incrementar el contador en cada iteración
            if nodo_actual.getClave() == clave:  # Comprobamos si el nodo actual tiene la clave buscada
                return indice, pasos  # Retornamos el índice y el número de pasos
            nodo_actual = nodo_actual.getSig()  # Avanzamos al siguiente nodo
        return -1, pasos  # Si no se encuentra, retornamos -1 y los pasos realizados

    def Recorrer(self):
        for i in range(self.__cant):
            print(f"Indice {i}: ", end="")
            aux = self.__arreglo[i]
            longitud = 0  # Reiniciar la longitud para cada índice
            while aux is not None:
                print(aux.getClave(), end=" -> ")
                aux = aux.getSig()
                longitud += 1  # Incrementar la longitud de la lista en este índice
            print("None")
            print(f"  Longitud de la lista en el índice {i}: {longitud}")


if __name__ == "__main__":
    tabla = TablaHashing(6)
    claves_insertar = [random.randint(0, 50) for _ in range(50)]
    for clave in claves_insertar:
        tabla.insertar(clave)
        
    indice, pasos = tabla.Buscar(4)
    if indice != -1:
        print(f"La clave 4 fue encontrada en el índice {indice} después de {pasos} pasos")
    else:
        print(f"La clave 4 no fue encontrada después de {pasos} pasos")
    
    tabla.Recorrer()