import numpy as np
import random

class TablaHashingDireccionamientoAbierto:
    def __init__(self, cant=0):
        self.__cant = cant
        self.__arreglo = [None] * cant  # Inicializamos el arreglo con None
    
    def funcion_hash(self, clave):
        return clave % self.__cant  # Método de la división  

    def insertar(self, clave):
        indice = self.funcion_hash(clave)
        original_indice = indice  # Guardamos el índice original para el ciclo

        while self.__arreglo[indice] is not None:  # Buscamos un espacio vacío
            # Si encontramos la clave, no insertamos duplicados
            if self.__arreglo[indice] == clave:
                return
            # Pasamos al siguiente índice (circular)
            indice = (indice + 1) % self.__cant
            if indice == original_indice:  # Si volvemos al índice original, la tabla está llena
                print("Tabla llena, no se puede insertar la clave")
                return

        self.__arreglo[indice] = clave  # Insertamos la clave en el índice encontrado

    def Buscar(self, clave):
        indice = self.funcion_hash(clave)
        original_indice = indice  # Guardamos el índice original para el ciclo
        pasos = 0  # Contador de pasos

        while self.__arreglo[indice] is not None:
            pasos += 1  # Incrementar el contador en cada iteración
            if self.__arreglo[indice] == clave:
                return indice, pasos  # Retornamos el índice y el número de pasos
            indice = (indice + 1) % self.__cant  # Pasamos al siguiente índice
            if indice == original_indice:  # Si volvemos al índice original, hemos revisado toda la tabla
                break

        return -1, pasos  # Si no se encuentra, retornamos -1 y los pasos realizados

    def Recorrer(self):
        for i in range(self.__cant):
            print(f"Indice {i}: ", end="")
            if self.__arreglo[i] is not None:  # Verificamos si hay una clave
                print(self.__arreglo[i], end=" -> ")
            else:
                print("None", end="")
            print()

if __name__ == "__main__":
    tabla = TablaHashingDireccionamientoAbierto(100)
    claves_insertar = [random.randint(0, 200) for _ in range(100)]
    
    print("Insertando usando direccionamiento abierto:")
    for clave in claves_insertar:
        tabla.insertar(clave)

    # Buscar un valor
    indice, pasos = tabla.Buscar(4)
    if indice != -1:
        print(f"La clave 4 fue encontrada en el índice {indice} después de {pasos} pasos")
    else:
        print(f"La clave 4 no fue encontrada después de {pasos} pasos")
    
    tabla.Recorrer()
