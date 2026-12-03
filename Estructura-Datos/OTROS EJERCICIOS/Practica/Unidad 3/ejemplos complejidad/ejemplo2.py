# 2 Suma
"""
def suma():
    n = int(input("Ingrese un número: "))
    m = 0
    for i in range(n):
        m = m + n
    print("Resultado:", m)
"""
#El bucle for i in range(n) se ejecuta n veces, cada iteración tiene operaciones O(1).Orden de complejidad : T2​(n)∈O(n)
#Agregamos un contador para contar el timepo de ejecucion 

def suma():
    contador = 0
    n = int(input("Ingrese un número: ")); contador += 1
    m = 0; contador += 1
    for i in range(n):
        m = m + n
        contador += 1
    print("Resultado:", m)
    print("Operaciones:", contador)
    
suma()
