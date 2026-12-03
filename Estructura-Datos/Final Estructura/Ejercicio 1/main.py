from Hashing import Hashing
import random


def calcularLongitud(tablaHash,claves):
    longitudes = []
    for clave in claves:
        longitud = tablaHash.buscar(clave)
        longitudes.append(longitud)
    return longitudes

def main():
    claves = [random.randint(40000000,47000000) for i in range(1000)]
    M = 1000
    tablaHash = Hashing(M)
    for clave in claves:
        tablaHash.insertar(clave)
    o = -1
    while o != 0:
        print("1- Mostrar claves")
        print("2- Buscar clave")
        print("3- Calcular longitud")
        print("0- Salir")
        o = int(input("Opción: "))
        if o == 1:
            elementos = tablaHash.mostrar()
            for i, elemento in enumerate(elementos):
                if elemento is not None:
                    print(f"Índice {i}: {elemento}")
        if o == 2:
            clave = int(input("Clave: "))
            tablaHash.buscar(clave)
        
    
    
    
    
    
    
if __name__ == '__main__':
    main()