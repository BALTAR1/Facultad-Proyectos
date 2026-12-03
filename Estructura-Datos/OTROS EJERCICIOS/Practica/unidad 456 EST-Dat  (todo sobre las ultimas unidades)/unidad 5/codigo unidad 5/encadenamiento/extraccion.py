import numpy as np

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
    
    def funcion_hash(self, clave):  # Método extraccion                
        clave_str = str(clave)
        parte = int(clave_str[-2:])
        return parte % self.__cant
    """
    primeros dos caracteres [:2]
    ultimos dos caracteres [-2:]
    solo el caracter 3   [3]
    solo los numeros pares [::2]
    solo numeros impares[1::2]
    desde el indice 2 hasta el 4 [2:5]  (sin el 5)
    """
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
        while nodo_actual is not None:  # Revisamos mientras haya nodos
            if nodo_actual.getClave() == clave:  # Comprobamos si el nodo actual tiene la clave buscada
                return True
            nodo_actual = nodo_actual.getSig()  # Avanzamos al siguiente nodo
        return False

    def Recorrer(self):
        for i in range(self.__cant):
            print(f"Indice {i}: ", end="")
            aux = self.__arreglo[i]
            while aux is not None:
                print(aux.getClave(), end=" -> ")
                aux = aux.getSig()
            print("None")

if __name__ == "__main__":
    tabla = TablaHashing(6)
    claves_insertar = [6010]
    for clave in claves_insertar:
        tabla.insertar(clave)
        
    print(f"La clave {6010} {'fue encontrada' if tabla.Buscar(6010) else 'no fue encontrada'}")
    
    tabla.Recorrer()
