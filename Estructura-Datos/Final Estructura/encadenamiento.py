class Nodo:
    def __init__(self, valor) -> None:
        self.valor = valor
        self.siguiente = None

class Encadenamietno:
    def __init__(self, tamaño) -> None:
        self.tamaño = tamaño
        self.arreglo_principal = [] * self.tamaño

    def metodo_division(self,clave):
        indice = clave % self.tamaño
        return indice
    
    def metodo_plegado(self,clave):
        plegado = 2
        clave_str = str(clave)
        lista_partes = []
        i = 0

        while i < len(clave_str):
            lista_partes.append(clave_str[i:i+plegado])
            i += plegado

        sumador_partes = 0

        for partes in lista_partes:
            sumador_partes += partes

        indice = sumador_partes % self.tamaño

        return indice
    
    def metodo_extraccion(self,clave):
        clave_str = str(clave)
        parte_extraida = int(clave_str[0]) + int(clave_str[1]) + int(clave_str[2]) 
        indice = parte_extraida % self.tamaño
        return indice
    
    def metodo_cuadrado(self,clave):
        clave_elevada = clave ** 2
        tamaño = 4
        clave_str  = str(clave_elevada)

        inicio = (len(clave_str) - tamaño) // 2 #nos plantamos en el centro de la clave y le sumamos el tamaño dsp

        subcadena = (clave_str[inicio:inicio+tamaño])

        indice = int(subcadena) % self.tamaño

        return indice
    
    def insertar(self,clave):
        indice = self.metodo_division(clave)
        while self.arreglo_principal:
            if self.arreglo_principal[indice] != None:
                self._insertar(indice,clave)
            else:
                self.arreglo_principal[indice] = clave
    
    def _insertar(self,indice,clave):
        nuevo_nodo = Nodo(clave)
        actual = self.arreglo_principal[indice]
        while actual.siguiente != None:
            actual = actual.siguiente
            
        actual.siguiente = nuevo_nodo




        