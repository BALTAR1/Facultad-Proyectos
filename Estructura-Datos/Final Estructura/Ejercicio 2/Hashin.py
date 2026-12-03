    #Metodo de la division
    def hash(self,clave):
        return clave % self.__M
            
            
    #Metodo de Extracion
    
    def hash(self,clave):
        clavestr = str(clave)
        digitos = clavestr[-3]
        indice = int(digitos)
        return indice % self.__M
    
            
    #Metodo de Plegado
    
    def hash(self,clave):
        clavestr = str(clave)
        suma = 0
        for i in range(len(clavestr),2):
            suma += int(clavestr[i:i+1])
        return suma % self.__M
    
    #Metodo del cuadrado medio
    
    def hash(self,clave):
        cuadrado = clave ** 2
        cuadradostr = str(cuadrado)
        longitud = len(cuadradostr)
        cant = len(str(self.__M-1))
        mitad = longitud // 2
        if longitud % 2 == 0:
            inicio = mitad - (cant // 2)
            fin = inicio + cant
            return int(cuadradostr[inicio-1:fin]) % self.__M
        elif longitud % 2 != 0:
            inicio = mitad - (cant // 2)
            fin = inicio + cant
            return int(cuadradostr[inicio:fin]) % self.__M
        
        
    #Metodo Alfanumerico
    
    def hash(self,clave):
        clavestr = ord(clave)
        suma = 0
        for i in range(len(clavestr)):
            suma += clavestr[i] * (10**i+1)
        return suma