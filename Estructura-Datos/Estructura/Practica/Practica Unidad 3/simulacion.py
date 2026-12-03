import random

class Nodo:
    def __init__(self, valor):
        self.valor = valor  
        self.siguiente = None
        
    def getValor(self):
        return self.valor
    
    def getSiguiente(self):
        return self.siguiente  

class Cola:
    def __init__(self):
        self.pr = None  
        self.ul = None  
        self.cant = 0   
        
    def getPr(self):
        return self.pr
    
    def getUl(self):
        return self.ul
        
    def getCant(self):
        return self.cant

    def vacio(self):
        return self.cant == 0

    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        if self.vacio():
            self.pr = nuevo_nodo  
            self.ul = nuevo_nodo
        else:
            self.ul.siguiente = nuevo_nodo  
            self.ul = nuevo_nodo  
        self.cant += 1

    def suprimir(self):
        if self.vacio():
            print("La cola está vacía")
            return None
        valor = self.pr.valor  
        self.pr = self.pr.siguiente  
        self.cant -= 1
        if self.vacio():  
            self.ul = None
        return valor

    def recorrer(self):
        if self.vacio():
            print("La cola está vacía")
        else:
            actual = self.pr
            while actual:
                print(actual.valor)
                actual = actual.siguiente

def simulacion2():
    cola = Cola()
    simulacion = 120  
    tiempo_actual = 0 
    tiempo_atencion = 5  
    tiempo_llegada = 2  
    sumar = 0 
    cont = 0  
    sum2 = 0
    cantidad_llegada = 0

    while tiempo_actual < simulacion:
        a = random.randint(0, 1)
        if a >= 0 and a <= 1/tiempo_llegada:
            cola.insertar(tiempo_actual)
            cantidad_llegada += 1
            print(f"[Tiempo {tiempo_actual}] Cliente llega y se inserta en la cola.")

        if tiempo_atencion == 5 and not cola.vacio():
            suprimido = int(cola.suprimir())
            sumar += tiempo_actual - suprimido  
            cont += 1  
            print(f"[Tiempo {tiempo_actual}] Cliente atendido, tiempo de espera: {tiempo_actual - suprimido}.")
            tiempo_atencion = 0 
        else:
            tiempo_atencion += 1  

        tiempo_actual += 1  

    if cont > 0:
        promedio_espera = sumar / cont
        print("Cantidad de clientes que llegaron: ",cantidad_llegada)
        print("cantidad de clientes atendidos: ",cont)
        print(f"Promedio de espera de los clientes: {promedio_espera} unidades de tiempo")
    else:
        print("No se atendieron clientes en la simulación.")
    cont2 = 0    
    while not cola.vacio():
        print("CAntidad de elementos de la cola: ",cola.getCant())
        valor = int(cola.suprimir())
        cont2 += 1
        sum2 += simulacion - valor
    tiempo_de_espera = sum2 / cont2
    print("Tiempo de espera de los clientes no atendidos es: ",tiempo_de_espera)

simulacion2()
