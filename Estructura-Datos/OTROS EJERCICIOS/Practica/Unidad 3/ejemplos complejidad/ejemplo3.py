# 3 Incremento
"""
def incremento():
    n = int(input("Ingrese un número: "))
    m = 0
    for i in range(n):
        m = m + 1
    print("Resultado:", m)
"""
#Tenemos dos bucles anidados de tamaño n, lo que implica: n×n=n2: Orden de complejidad :T3​(n)∈O(n2) 
#Agregamos un contador para contar el timepo de ejecucion 

def incremento():
    contador = 0
    n = int(input("Ingrese un número: ")); contador += 1
    m = 0; contador += 1
    for i in range(n):
        for j in range(n):
            m = m + 1
            contador += 1
    print("Resultado:", m)
    print("Operaciones:", contador)

incremento()