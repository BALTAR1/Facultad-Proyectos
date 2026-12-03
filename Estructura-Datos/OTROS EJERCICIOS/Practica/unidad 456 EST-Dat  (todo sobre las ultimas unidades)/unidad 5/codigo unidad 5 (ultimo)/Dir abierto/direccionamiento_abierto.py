"""
Direccionamiento abierto (Open Addressing)
En el direccionamiento abierto, cuando se produce una colisión, se busca la siguiente posición disponible en la tabla hash para almacenar el elemento. 
Hay varias técnicas de direccionamiento abierto, como la línea lineal, la cuadrática y la doble dispersión.

Ventajas:
No requiere listas enlazadas o arreglos adicionales
Puede ser más eficiente en términos de memoria que el encadenamiento y los buckets

Desventajas:
Puede requerir más tiempo para insertar y eliminar elementos si la tabla hash está muy llena
Puede ser más difícil de implementar que el encadenamiento y los buckets"""
import numpy as np  
class TablaHashing:  #direccionamiento abierto
    def __init__(self, cant):
        self.__cant = cant
        # Creamos un arreglo de tamaño 'cant' inicializado con 'None' para almacenar las claves
        self.__arreglo = np.full(cant, None)
    
    def hash_division(self, clave):# Calcula el índice tomando el módulo de la clave con el tamaño de la tabla.
        return clave % self.__cant
    
    def hash_plegado(self, clave):
        clave_str = str(clave)  # Convertimos la clave en cadena de caracteres
        partes = [int(clave_str[i:i+2]) for i in range(0, len(clave_str), 2)] # Separamos la clave en partes de 2 dígitos
        return sum(partes) % self.__cant # Sumamos las partes y tomamos el módulo con el tamaño de la tabla
    
    def hash_extraccion(self, clave):
        clave_str = str(clave)  # Convertimos la clave en cadena
        parte = int(clave_str[-2:])  # Tomamos los últimos dos dígitos de la clave
        return parte % self.__cant  # Devolvemos el módulo de la parte con el tamaño de la tabla
    
    def hash_cuadradoMedio(self, clave):
        mult = clave * clave  # Multiplicamos la clave por sí misma
        digMedio = (mult // 100) % 100 # Extraemos los dos dígitos del medio y calculamos el módulo
        return digMedio % self.__cant
    
    def hash_alfanumerica(self, clave):
        suma_ascii = sum(ord(c) for c in clave)  # Sumamos los valores ASCII de cada carácter en la clave
        return suma_ascii % self.__cant  # Tomamos el módulo con el tamaño de la tabla
        
    def insertar(self, clave):
        indice = self.hash_division(clave)  # Calculamos el índice inicial
        #original_indice = indice  # Guardamos el índice original para detectar ciclos
    
        while self.__arreglo[indice] != None:  # Mientras el índice esté ocupado...
            indice = (indice + 1) % self.__cant  # si esta ocupado, incrementa el indice 
            #if indice == original_indice:  # Si volvemos al índice original, la tabla está llena
                #print(f"No se puede insertar la clave {clave}.")   #esta mal 
            return
        self.__arreglo[indice] = clave  # Si encontramos un espacio libre, insertamos la clave
        print(f"Clave {clave} insertada en el índice {indice}.")


    def buscar2(self,clave):
        indice = self.hash_division(clave)
        original_indice = indice    # Guardamos el índice original para detectar ciclos

        while self.__arreglo[indice] != clave:
            indice= (indice+1) % self.__cant   # prueba lineal: pasamos al siguiente índice
            if indice == original_indice:      # Si volvemos al índice original, la clave no está en la tabla
                print(f"La clave {clave} no fue encontrada.")
                return
        if self.__arreglo[indice] == clave:
            print(f"La clave {clave} fue encontrada en el índice {indice}")
     
    def recorrer(self):
        for i in range(self.__cant):  # Iteramos sobre todos los índices
            print(f"Índice {i}: {self.__arreglo[i]}")


if __name__ == "__main__":
    N = int(50 // 0.7)
    tabla = TablaHashing(N)
   
    claves_insertar = [10, 22, 33, 44, 55, 66, 1, 2, 3]
    
    # Insertamos las claves en la tabla
    for clave in claves_insertar:
        tabla.insertar(clave)
    tabla.buscar2(10)
    
    tabla.recorrer()