""""
Cubos (Buckets)
En los cubos, cada ranura en la tabla hash contiene un pequeño arreglo o "cubo" de elementos. Cuando ocurre una colisión, el nuevo elemento se almacena en la próxima ranura disponible en el cubo.

Ventajas:

Mejor rendimiento de caché que el encadenamiento
Puede reducir la agrupación
Tiempos de búsqueda y inserción más rápidos

Desventajas:
Más complejo de implementar que el encadenamiento
Puede seguir sufriendo de agrupación si los cubos son demasiado pequeños"""

import numpy as np
class TablaHashing:
    def __init__(self, cant=0):  # Creamos un arreglo de diccionarios con listas y contadores
        self.__cant = cant
        self.__arreglo = [{'bucket': [], 'contador': 0} for _ in range(cant)]
    
    def hash_division(self, clave):  #retorna el módulo de la clave entre la cantidad de buckets
        return clave % self.__cant
    
    def hash_plegado(self, clave):
        clave_str = str(clave)  # Convertimos la clave en una cadena y la separamos en partes de 2 dígitos
        partes = [int(clave_str[i:i+2]) for i in range(0, len(clave_str), 2)]
        # Sumamos las partes y tomamos el módulo con la cantidad de buckets
        return sum(partes) % self.__cant
    
    def hash_extraccion(self, clave):  # Función que usa los últimos dos dígitos de la clave (método de la extracción)
        clave_str = str(clave)
        parte = int(clave_str[-2:])
        return parte % self.__cant
    
    def hash_cuadradoMedio(self, clave):
        mult = clave * clave
        # Extraemos los dígitos del medio del cuadrado de la clave y tomamos el módulo con la cantidad de buckets
        digMedio = (mult // 100) % 100
        return digMedio % self.__cant
    
    def hash_alfanumerica(self, clave):
        # Sumamos los valores ASCII de cada carácter en la clave y tomamos el módulo con la cantidad de buckets
        suma_ascii = sum(ord(c) for c in clave)
        return suma_ascii % self.__cant
    
    def insertar(self, clave):  # Insertar una clave en la tabla usando el hash de plegado
        indice = self.hash_plegado(clave)
        # Verificamos si la clave ya existe en el bucket antes de insertarla
        if clave not in self.__arreglo[indice]['bucket']:
            self.__arreglo[indice]['bucket'].append(clave)  # Insertamos la clave en el bucket correspondiente
            self.__arreglo[indice]['contador'] += 1  # Aumentamos el contador del bucket
            print(f"Clave {clave} insertada en el bucket {indice}.")
        else:
            print(f"Clave {clave} ya existe en el bucket {indice}.")
    
    def buscar2(self,clave):
        indice= self.hash_plegado(clave)
        if clave in self.__arreglo[indice]['bucket']:
            print(f"la clave {clave} fue encontrada en el indice {indice}")
        else:
            print(f"La clave {clave} no se encontro")


    def recorrer(self):
        # Imprimimos los índices, sus buckets y el contador de cada uno
        for i, item in enumerate(self.__arreglo):
            print(f"Bucket {i}: {item['bucket']} (Cantidad de elementos: {item['contador']})")


if __name__ == "__main__":
    # Creamos una tabla hash con 6 buckets
    tabla = TablaHashing(6)
    
    # Lista de claves a insertar en la tabla
    claves_insertar = [10, 22, 33, 44, 55, 66, 77, 88, 99, 100, 34, 15, 56, 50 , 27, 10]

    
    # Insertamos cada clave en la tabla
    for clave in claves_insertar:
        tabla.insertar(clave)
    
    tabla.buscar2(22)
    tabla.buscar2(19)
    
    # Recorremos e imprimimos todo el contenido de la tabla hash
    tabla.recorrer()

