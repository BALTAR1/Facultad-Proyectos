class Buckets:
    def __init__(self, num_Buckets, tamaño_Bucket) -> None:
        self.tamaño_buckets = tamaño_Bucket
        self.num_buckets = num_Buckets

        area_overflow = (self.num_buckets * 0.2)

        self.area_principal = [[None] * tamaño_Bucket for _ in range(num_Buckets)] 
        self.areaa_overflow = [[None] * area_overflow for _ in range(num_Buckets)]

    def metodo_division(self,clave):
        indice = clave % self.tamaño_buckets
        return indice
    
    def metodo_plegado(self,clave):
        plegado = 2
        clave_str = str(clave)
        i = 0
        lista_plegados = []

        for i in len(clave_str):
            lista_plegados.append(clave_str[i:i+plegado])
            i += plegado

        suma_de_las_partes = 0

        for partes in lista_plegados:
            suma_de_las_partes += int(partes)

        indice = suma_de_las_partes % self.tamaño_buckets

        return indice
    
    def metodo_extraccion(self,clave):
        clave_str = str(clave)

        extraccion = int(clave_str[0]) + int(clave_str[1]) + int(clave_str[2]) 

        indice  = int(extraccion) % self.tamaño_buckets

        return indice
    
    def metodo_cuadrado_medio(self,clave):
        clave_elevada = clave ** 2

        tamaño = 4

        clave_elevada_str = str(clave_elevada)

        inicio = (clave_elevada_str - tamaño) // 2

        extraccion = (clave_elevada_str[inicio:inicio+tamaño])

        indice = int(extraccion) % self.tamaño_buckets

    def insertar(self,clave):
        indice = self.metodo_division(clave)
        contador = 0
        if self.area_principal:
            if self.area_principal[indice][contador] is None:
                self.area_principal[indice][contador] = clave
                contador += 1
            else:
                if contador < self.tamaño_buckets:
                    self.area_principal[indice][contador] = clave
                else:
                    print("Hubo desbordamiento del Bucket")
                    self.insertar_en_overflow(clave,indice)
        return
    
    def insertar_en_overflow(self,clave,indice):
        contador = 0
        if self.areaa_overflow:
            if self.areaa_overflow[indice][contador] is None:
                self.areaa_overflow[indice][contador] = clave
                contador += 1
            else:
                if contador < self.tamaño_buckets:
                    self.areaa_overflow[indice][contador] = clave
                    contador += 1
                else:
                    print("Overflow desbordado")
        return
    
    def buscar_clave(self,clave):
        indice = self.metodo_division(clave)
        contador = 0
        while self.area_principal:
            if self.area_principal[indice][contador] == clave:
                return True
            else:
                contador += 1
        return



            
