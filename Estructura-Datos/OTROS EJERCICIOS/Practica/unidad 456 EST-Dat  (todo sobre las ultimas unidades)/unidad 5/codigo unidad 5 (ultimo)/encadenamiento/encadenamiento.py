"""Encadenamiento (Chaining)
    En el encadenamiento, cada cubo en la tabla hash contiene una lista enlazada de elementos que se dirigen al mismo índice. Cuando ocurre una colisión, el nuevo elemento se agrega simplemente a la lista existente.

    Ventajas:

    Fácil de implementar
    Buen rendimiento de caché
    Puede manejar grandes cantidades de datos
    Desventajas:

    Puede llevar a un rendimiento pobre si las listas se vuelven demasiado largas
    Puede sufrir de agrupación, donde ciertas áreas de la tabla se vuelven sobrecargadas"""
import numpy as np  # Importamos la librería numpy para crear arreglos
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

class TablaHashing:  # encadenamiento
    def __init__(self, cant):
        self.__cant = cant  # Tamaño de la tabla hash
        self.__arreglo = np.full(cant, None)  # Crea un arreglo de tamaño 'cant', inicializado con None, para almacenar las listas enlazadas
    
    def hash_division(self, clave):
        return clave % self.__cant  # Retorna el índice calculado
    
    def hash_plegado(self, clave):
        clave_str = str(clave)  # Convertimos la clave a cadena de caracteres
        partes = [int(clave_str[i:i+2]) for i in range(0, len(clave_str), 2)] # Separamos la clave en partes de 2 dígitos     
        return sum(partes) % self.__cant  # Sumamos las partes y calculamos el módulo con el tamaño de la tabla
    
    def hash_extraccion(self, clave):
        clave_str = str(clave)  # Convertimos la clave a cadena
        parte = int(clave_str[-2:])  # Extraemos los últimos dos dígitos de la clave
        return parte % self.__cant  # Retornamos el índice calculado
    
    def hash_cuadradoMedio(self, clave):
        mult = clave * clave  # Elevamos la clave al cuadrado
        digMedio = (mult // 100) % 100  # Extraemos dos dígitos del medio
        return digMedio % self.__cant  # Retornamos el índice calculado
    
    def hash_alfanumerica(self, clave):
        suma_ascii = sum(ord(c) for c in clave)  # Sumar los valores ASCII de cada carácter
        return suma_ascii % self.__cant  # Retornamos el índice calculado
    
    def insertar(self, clave):
        indice = self.hash_division(clave)  # Calculamos el índice usando el método de hash por división
        nuevo = Nodo()  # Creamos un nuevo nodo
        nuevo.setClave(clave)  # Asignamos la clave al nodo

        if self.__arreglo[indice] is None:# Si el índice está vacío, insertamos el nuevo nodo directamente en esa posición
            self.__arreglo[indice] = nuevo
        else: # Si el índice ya está ocupado, buscamos el final de la lista enlazada
            nodo_actual = self.__arreglo[indice]
            while nodo_actual.getSig() != None:
                nodo_actual = nodo_actual.getSig()
            nodo_actual.setSig(nuevo) # Insertamos el nuevo nodo al final de la lista enlazada
    
    def Buscar(self,clave):
        indice = self.hash_division(clave)                                                   
        nodo_actual = self.__arreglo[indice]  # Obtenemos el nodo en ese índice              
        while nodo_actual != None:            # Recorremos la lista enlazada                 
            if nodo_actual.getClave() == clave: # Si encontramos la clave                    
                print(f"clave {clave} encontrada") 
            nodo_actual= nodo_actual.getSig()     # Avanzamos al siguiente nodo
            return                        # Finalizamos la búsqueda al encontrar la clave
        print(f"la clave {clave} no encontrada")

    def Recorrer(self):
        for i in range(self.__cant):
            print(f"Indice {i}: ", end="")  # Imprimimos el índice actual
            aux = self.__arreglo[i]  # Obtenemos el nodo en el índice actual
            while aux != None:  # Recorremos la lista enlazada en este índice
                print(aux.getClave(), end=" -> ")  # Imprimimos la clave del nodo actual
                aux = aux.getSig()  # Avanzamos al siguiente nodo
            print("None")  # Indicamos el final de la lista enlazada
    
if __name__ == "__main__":
    # Crea tabla hash con 6 posiciones
    tabla = TablaHashing(6)
    
    claves_insertar = [10, 22, 33, 44, 55, 66, 77, 88, 99]
    
    # Insertamos las claves en la tabla
    for clave in claves_insertar:
        tabla.insertar(clave)
    
    tabla.Buscar(10)
    tabla.Buscar(70)
    
    # Recorremos e imprimimos el contenido de la tabla
    tabla.Recorrer()
