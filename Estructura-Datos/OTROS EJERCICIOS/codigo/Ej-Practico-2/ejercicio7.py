import random
import time 
class Nodo:
    def __init__(self, elemento):
        self.elemento = elemento
        self.siguiente = None

class ColaEnlazada:
    def __init__(self):
        self.__primero = None
        self.__ultimo = None

    def crear(self):
        self.__primero = None
        self.__ultimo = None

    def vacia(self):
        return self.__primero is None

    def insertar(self, elemento):
        nodo = Nodo(elemento)
        if self.vacia():
            self.__primero = nodo
            self.__ultimo = nodo
        else:
            self.__ultimo.siguiente = nodo
            self.__ultimo = nodo

    def suprimir(self):
        if not self.vacia():
            elemento = self.__primero.elemento
            self.__primero = self.__primero.siguiente
            if self.__primero is None:
                self.__ultimo = None
            return elemento
        else:
            raise IndexError("La cola está vacía")

    def recorrer(self):
        nodo_actual = self.__primero
        while nodo_actual:
            print(nodo_actual.elemento)
            nodo_actual = nodo_actual.siguiente
    
    def tamaño(self):
        nodo_actual = self.__primero
        count = 0
        while nodo_actual:
            count += 1
            nodo_actual = nodo_actual.siguiente
        return count
    
    def max_tiempo_espera(self):
        max_tiempo = 0
        nodo_actual = self.__primero
        while nodo_actual:
            tiempo_espera = nodo_actual.tiempo_llegada - self.__primero.tiempo_llegada
            if tiempo_espera > max_tiempo:
                max_tiempo = tiempo_espera
            nodo_actual = nodo_actual.siguiente
        return max_tiempo

class Cajero:
    def __init__(self, tiempo_atencion):
        self.__tiempo_atencion = tiempo_atencion
        self.__cola = ColaEnlazada()
        self.__cola.crear()

    def get_cola(self):
        return self.__cola

    def atender_cliente(self):
        if not self.__cola.vacia():
            cliente = self.__cola.suprimir()
            print(f"Atendiendo a cliente {cliente} en cajero {self.__tiempo_atencion} minutos")
            time.sleep(self.__tiempo_atencion)
           
            
        else:
            print("No hay clientes en la cola")
    
    def agregar_cliente(self, cliente):
        self.__cola.insertar(cliente)
    
def elegir_cajero(cajeros):
    cajero_elegido = random.choice(cajeros)
    return cajero_elegido

def simular_llegada_clientes(cajeros, tiempo_simulacion):
    total_clientes = 0
    clientes_atendidos = 0
    total_espera_atendidos = 0
    total_espera_sin_atender = 0
    tiempo_actual = 0
    while tiempo_actual < tiempo_simulacion:
        tiempo_llegada = random.expovariate(1.0 / 2.0)  # Tiempo de llegada promedio de 2 minutos
        tiempo_actual += tiempo_llegada
        clientes = [cajero.get_cola() for cajero in cajeros]
        colas_cortas = [cola for cola in clientes if cola.tamaño() == min([c.tamaño() for c in clientes])]
        cajero_elegido = random.choice([cajero for cajero, cola in zip(cajeros, clientes) if cola in colas_cortas])
        cajero_elegido.agregar_cliente(f"Cliente {int(tiempo_actual)}")
        print(f"Llegó cliente {int(tiempo_actual)} a las {tiempo_actual:.2f} minutos")
        
        for cajero in cajeros:
            cajero.atender_cliente()
        for cola in clientes:
            max_tiempo_espera = cola.max_tiempo_espera()
           
        clientes_sin_atender = total_clientes - clientes_atendidos
        if clientes_sin_atender > 0:
            promedio_espera_sin_atender = total_espera_sin_atender / clientes_sin_atender
        else:
            promedio_espera_sin_atender = 0  
        
        clientes_atendidos += 1    
        if clientes_atendidos > 0:
            promedio_espera_atendidos = total_espera_atendidos / clientes_atendidos
        else:
            promedio_espera_atendidos = 0  
        print(f"Tiempo máximo de espera en cola: {max_tiempo_espera} minutos")
        print(f"Cantidad de clientes atendidos: {clientes_atendidos}")
        print("Cantidad de clientes que quedaron sin atender:", clientes_sin_atender)
        print("Promedio de espera de los clientes atendidos:", promedio_espera_atendidos)
        print("Promedio de espera de los clientes sin atender:", promedio_espera_sin_atender)

cajero1 = Cajero(5)
cajero2 = Cajero(3)
cajero3 = Cajero(4)

cajeros = [cajero1, cajero2, cajero3]

simular_llegada_clientes(cajeros, 5)  # Simulación durante 2 horas (120 minutos)