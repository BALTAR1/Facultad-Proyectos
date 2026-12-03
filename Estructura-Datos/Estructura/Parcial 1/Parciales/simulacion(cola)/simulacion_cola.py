# simulacion_cola.py
"""
Simulación de atención en una entidad bancaria con una sola cola y dos cajeros.
Llegada de clientes cada 3 minutos. Cajero 1 atiende en promedio en 4 minutos, cajero 2 en 5 minutos.
"""
import random
from collections import deque

definir_objeto_datos = "Cola de clientes, cada cliente tiene un tiempo de llegada y tiempo de atención."

class Cliente:
    def __init__(self, tiempo_llegada):
        self.tiempo_llegada = tiempo_llegada
        self.tiempo_inicio = None
        self.tiempo_fin = None
        self.cajero = None

class Cajero:
    def __init__(self, id, tiempo_promedio):
        self.id = id
        self.tiempo_promedio = tiempo_promedio
        self.tiempo_libre = 0

    def atender(self, cliente, tiempo_actual):
        cliente.tiempo_inicio = max(tiempo_actual, self.tiempo_libre)
        cliente.tiempo_fin = cliente.tiempo_inicio + random.randint(self.tiempo_promedio-1, self.tiempo_promedio+1)
        cliente.cajero = self.id
        self.tiempo_libre = cliente.tiempo_fin

# Parámetros de simulación
TIEMPO_SIMULACION = 60  # minutos
FRECUENCIA_LLEGADA = 3  # minutos
TIEMPO_CAJERO_1 = 4
TIEMPO_CAJERO_2 = 5

cola = deque()
cajero1 = Cajero(1, TIEMPO_CAJERO_1)
cajero2 = Cajero(2, TIEMPO_CAJERO_2)
clientes = []

# Generar clientes
tiempo = 0
while tiempo < TIEMPO_SIMULACION:
    cliente = Cliente(tiempo)
    cola.append(cliente)
    clientes.append(cliente)
    tiempo += FRECUENCIA_LLEGADA

# Simulación de atención
tiempo_actual = 0
while cola:
    # El cajero que esté libre primero atiende al siguiente cliente
    if cajero1.tiempo_libre <= cajero2.tiempo_libre:
        cajero1.atender(cola.popleft(), tiempo_actual)
        tiempo_actual = cajero1.tiempo_libre
    else:
        cajero2.atender(cola.popleft(), tiempo_actual)
        tiempo_actual = cajero2.tiempo_libre

# Resultados
print(f"Cantidad de clientes atendidos: {len(clientes)}")
for cliente in clientes:
    print(f"Cliente llegó en {cliente.tiempo_llegada} min, atendido por cajero {cliente.cajero} de {cliente.tiempo_inicio} a {cliente.tiempo_fin} min")
