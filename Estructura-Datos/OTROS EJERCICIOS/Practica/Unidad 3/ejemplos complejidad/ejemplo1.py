# 1 Producto
"""
def producto():
    m = 0
    n = int(input("Ingrese un número: "))
    m = n * n
    print("Resultado:", m)
"""

#Todas las operaciones son constantes (asignación, input, multiplicación, print).Orden de complejidad: T1​(n)∈O(1)
#Agregamos un contador para contar el timepo de ejecucion 

def producto():
    contador = 0
    m = 0; contador += 1
    n = int(input("Ingrese un número: ")); contador += 1
    m = n * n; contador += 1
    print("Resultado:", m)
    print("Operaciones:", contador)

producto()