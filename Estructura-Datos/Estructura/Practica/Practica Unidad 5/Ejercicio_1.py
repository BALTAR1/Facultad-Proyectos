import random
#El factor de carga unicamente lo usaremos en el direccionamiento abierto, solamente en ese metodo de direccionamiento!!
class TablaHash:
    def __init__(self, tamanio) -> None:
        self.tamanio = tamanio
        self.tabla = [None] * self.tamanio
        self.contador = 0
        
    def metodo_division(self,clave):
        return clave % self.tamanio
    
    def insertar(self, clave):
        indice = self.metodo_division(clave)
        while self.tabla[indice] is not None:
            indice = (indice + 1) % self.tamanio
        self.tabla[indice] = clave
        
    def buscar(self, clave):
        indice = self.metodo_division(clave)
        while self.tabla[indice] and self.tabla[indice] != clave:
            self.contador += 1
            indice = (indice + 1) % self.tamanio
        return self.contador
    
    def recorrer(self):
        
        for i in self.tabla:
            print(i)
        
if __name__ == "__main__":
    tamanio = 5
    tabla = TablaHash(tamanio)
    
    claves = random.sample(range(1,10),5)
    for clave in claves:
        tabla.insertar(clave)
        
    tabla.recorrer()
    clave_aleatoria = random.choice(claves)
    longitud = tabla.buscar(claves)
    
    print('La longitud de la secuecnia es: ',longitud)
   
    