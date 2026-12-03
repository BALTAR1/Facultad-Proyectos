class direccionamientoAbierto:
    def __init__(self, tamaño) -> None:
        self.tamaño = tamaño
        self.arreglo = [] * tamaño

    def metodo_Division(self,clave):
        indice = clave % self.tamaño
        return indice
    
    def metodo_Plegado(self,clave):
        plegado = 2
        lista_particiones = []
        clave_str = str(clave)
        i = 0
        while i < len(clave_str):
            lista_particiones.append(clave_str[i:i+plegado])
            i += plegado
        
        suma_de_las_partes = 0

        for partes in lista_particiones:
            suma_de_las_partes += partes

        indice  = suma_de_las_partes % self.tamaño

        return indice
    
    def metodo_Extraccion(self,clave):
        clave_str = str(clave)
        extracion = int(clave_str[0]) + int(clave_str[1]) + int(clave_str[2])
        indice = extracion % self.tamaño
        return indice
    
    def metodo_Cuadrado_Medio(self,clave):
        clave_cuadrado = int(clave) * int(clave)
        tamaño_subcadena = 4
        clave_cuadrado_str = str(clave_cuadrado)
        
        inicio = (len(clave_cuadrado_str) - tamaño_subcadena) // 2
        
        subcadena_central = (clave_cuadrado_str[inicio:inicio+tamaño_subcadena])

        indice = int(subcadena_central) % self.tamaño

        return indice
    
    def insertar_direccionamietno_Abierto(self,x):
        indice = self.metodo_Division(x)
        while self.arreglo[indice] is not None:
            indice = (indice + 1) % self.tamaño
        self.arreglo[indice] = x

    def buscar_elemento(self,clave):
        contador_busquedas = 0
        indice = self.metodo_Division(clave)
        while self.arreglo[indice] is not None:
            if self.arreglo[indice] != clave:
                print("La clave no se encuentra en el indice esperado, hubo colision anteriormente")
                indice = (indice + 1) % self.tamaño
                contador_busquedas += 1
            else:
                print("Se encontro en el primer intento y en el indice esperado")
        return contador_busquedas
                





