import random
class Nodo:
    def __init__(self, valor) -> None:
        self.valor = valor
        self.siguiente = None

class Ejercicio3:
    def __init__(self, tamaño) -> None:
        self.tamaño = tamaño
        self.tabla = [None] * self.tamaño
        self.sinonimas = [None] * self.tamaño
        self.cabeza = None
    
    def funcion_transformacion(self, clave):
        tamaño_fijo = 2
        lista_particiones = []
        clave_str = str(clave)
        i = 0
        while i < len(clave_str):
            lista_particiones.append(clave_str[i:i+tamaño_fijo])
            i += tamaño_fijo
        partes_sumadas = 0
        for particion in lista_particiones:
            partes_sumadas += int(particion)

        indice = partes_sumadas % self.tamaño

        return indice
    
    def insertar(self,x):
        nodito = Nodo(x)
        indice = self.funcion_transformacion(x)
        if self.tabla[indice] is None:
            self.tabla[indice] = nodito
        else:
            self.listaEnlazada(indice, x)

    def listaEnlazada(self, indice, x):
        contador = 1
        nuevo_nodo = Nodo(x)
        actual = self.tabla[indice]
        while actual.siguiente is not None:
            actual = actual.siguiente
            contador += 1
        contador += 1 
        self.sinonimas[indice] = contador
        actual.siguiente = nuevo_nodo

    def imprimir_listas_sinonimas(self):
        for i in range(len(self.tabla)):
            if self.tabla[i] is not None:
                print(f"Índice {i}:")
                actual = self.tabla[i]
                while actual is not None:
                    print(actual.valor, end=" -> ")
                    actual = actual.siguiente
                print(f"Longitud de la lista: {self.sinonimas[i]}")
                print("------------------------")

if __name__ == "__main__":

    tabla = Ejercicio3(10)

    claves = [random.randint(0,100) for _ in range(100)]

    for x in claves:
        tabla.insertar(x)

    tabla.imprimir_listas_sinonimas()

    










            

            



        
