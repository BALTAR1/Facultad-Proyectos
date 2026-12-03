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
    
    def funcion_hash(self, clave):  
        suma_ascii = sum(ord(c) for c in clave)  # Sumar los valores ASCII de cada carácter
        return suma_ascii % self.__cant  # Tomar el módulo con el tamaño de la tabla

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
    
    # Corregimos la clave alfanumérica, que debe estar entre comillas
    claves_insertar = ["abc133"]
    
    for clave in claves_insertar:
        tabla.insertar(clave)
        
    print(f"La clave {'abc133'} {'fue encontrada' if tabla.Buscar('abc133') else 'no fue encontrada'}")
    
    tabla.Recorrer()
