import numpy as np
import random
class Ejercicio4:
    def __init__(self, tamaño_tabla, tamaño_bucket,tamaño_overflow) -> None:
        self.tamaño_tabla = tamaño_tabla
        self.tamaño_bucket = tamaño_bucket
        self.tamaño_overflow = tamaño_overflow
        self.tabla = [None] * self.tamaño_tabla
        self.bucket = [np.empty(tamaño_bucket,dtype=object) for _ in range(self.tamaño_tabla)]
        self.bucket_overflow = np.empty(tamaño_overflow, dtype=object)

    def funcion_transformacion(self,clave):
        clave_str = str(clave)
        parte_destacada = int(clave_str[0]) + int(clave_str[1]) + int(clave_str[2])
        indice = parte_destacada % self.tamaño_tabla
        return indice
    
    def insertar(self,x):
        contador_desborde = 0
        indice = self.funcion_transformacion(x)
        if self.tabla[indice] is None:
            self.tabla[indice] = x
        else:
            contador = 0
            if contador < self.tamaño_bucket:
                if self.bucket[indice][contador] is None:
                    self.bucket[indice][contador] = x
                contador += 1
            else:
                contador_desborde += 1
                self.area_overflow(x)
        return contador_desborde
    
    def area_overflow(self,x):
        contador = 0
        if contador < self.tamaño_overflow:
            self.bucket_overflow[contador] = x
            contador += 1
        else:
            print("Area de overflow desbordada")

    def mostrar_tabla(self):
        for i in range(len(self.tabla)):
            if self.tabla[i] is not None:
                print("Para el bucket del indice {}: {}".format(i,self.tabla[i]))
                bucket_vacio = True
                for j in range(len(self.bucket[i])):
                    if self.bucket[i][j] is not None:
                        print("Elemento en bucket: ", self.bucket[i][j])
                        bucket_vacio = False
                if bucket_vacio:
                    print("No hay colisiones en este bucket")

    def mostrar_overflow(self):
        print("Claves en area Overflow")
        for i in range(self.tamaño_overflow):
            if self.bucket_overflow[i] is None:
                print("No hay claves en overflow")
            else:
                print("Clave: ",self.bucket_overflow[i])

if __name__ == "__main__":
    tabla = Ejercicio4(10,5, 2)

    claves = [random.randint(100,1000) for _ in range(10)]

    for x in claves:
        print("Claves a insertar: ",x)
        print("---------------------")
        tabla.insertar(x)

    tabla.mostrar_tabla()

    tabla.mostrar_overflow()
    
    cant_desbordes = tabla.insertar(x)
    print("La cantidad de buckets desbordados es de: ",cant_desbordes)
    

    




