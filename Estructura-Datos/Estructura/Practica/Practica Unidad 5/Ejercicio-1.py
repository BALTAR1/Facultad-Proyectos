import random
class ejercicio1:
    def __init__(self, tamaño) -> None:
        self.tabla = [None] * tamaño
        self.tamaño = tamaño

    def funcion_transformacion(self,clave):
        return clave % self.tamaño
    
    def insertar(self, x):
        colisiones = 0
        indice = self.funcion_transformacion(x)
        print("Para la clave {} le corresponde el indice {}".format(x,indice))
        while self.tabla[indice] is not None:
            indice = (indice + 1) % self.tamaño
            colisiones += 1
        self.tabla[indice] = x
        print("Colsion: ", colisiones)

    def mostrar(self):
        for i in range(len(self.tabla)):
            print("El indice {} contiene a la clave {}".format(i,self.tabla[i]))


    def buscar(self,x):
        longitud = 0
        indice = self.funcion_transformacion(x)
        while self.tabla[indice] is not None:
            if self.tabla[indice] != x:
                longitud += 1
                indice = (indice + 1) % self.tamaño
        print('La longitud de la secuencia es de: ',longitud)
            
if __name__ == '__main__':
    tabla = ejercicio1(10)
    
    #los corchetes son para crear una lista vacia 
    #el _ se usa para iterar sobre el rango y no se utilizara en el 
    #codigo como puede ser una variable de control i
    claves = [random.randint(0,100) for _ in range(10)]

    print("Claves a insertar:")
    for x in claves:
        print(x)

    for x in claves:
        tabla.insertar(x)

    print("\nTabla de hash:")
    tabla.mostrar()

    x = int(input('Ingrese una clave a buscar del 0-100: '))
    tabla.buscar(x)
    