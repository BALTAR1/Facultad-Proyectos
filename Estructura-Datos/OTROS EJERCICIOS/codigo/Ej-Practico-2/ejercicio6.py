import random

# Clase ColaSecuencial
class ColaSecuencial:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.datos = [None] * capacidad
        self.cabeza = 0
        self.final = 0
        self.tamano = 0

    def vacia(self):
        return self.tamano == 0

    def insertar(self, trabajo):
        if self.tamano == self.capacidad:
            return False  # Si la cola está llena
        self.datos[self.final] = trabajo
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        return True

    def suprimir(self):
        if self.vacia():
            return None  # Si la cola está vacía
        trabajo = self.datos[self.cabeza]
        self.cabeza = (self.cabeza + 1) % self.capacidad
        self.tamano -= 1
        return trabajo

# Clase Trabajo
class Trabajo:
    def __init__(self, tiempo_impresion):
        self.tiempo_impresion = tiempo_impresion
        self.tiempo_espera = 0

# Simulación de la impresora
def simular_impresora(num_trabajos, capacidad_cola, tiempo_max_proceso=5, intervalo_llegada=5):
    cola = ColaSecuencial(capacidad_cola)
    total_espera = 0
    trabajos_impresos = 0
    trabajos_rechazados = 0
    tiempo_actual = 0

    for _ in range(num_trabajos):
        # Nuevo trabajo llega
        tiempo_actual += intervalo_llegada
        nuevo_trabajo = Trabajo(random.randint(1, 10))

        # Intentar agregar el trabajo a la cola
        if not cola.insertar(nuevo_trabajo):
            trabajos_rechazados += 1  # La cola está llena, trabajo rechazado
            continue

        # Procesar el trabajo si la cola no está vacía
        trabajo_en_proceso = cola.suprimir()
        if trabajo_en_proceso.tiempo_impresion > tiempo_max_proceso:
            # El trabajo no se completó, reinserta con tiempo restante
            trabajo_en_proceso.tiempo_impresion -= tiempo_max_proceso
            cola.insertar(trabajo_en_proceso)
        else:
            # El trabajo se completa
            trabajos_impresos += 1
            total_espera += tiempo_actual - trabajo_en_proceso.tiempo_espera

    trabajos_rechazados += cola.tamano  # Trabajos que quedaron en la cola sin ser atendidos

    # Calcular el promedio de espera
    promedio_espera = total_espera / trabajos_impresos if trabajos_impresos > 0 else 0

    return trabajos_rechazados, promedio_espera


# Configuración de la simulación
num_trabajos = 10  # Número de trabajos
capacidad_cola = 10  # Capacidad de la cola

# Ejecutar la simulación
trabajos_no_atendidos, promedio_espera = simular_impresora(num_trabajos, capacidad_cola)

# Mostrar resultados
print(f"Trabajos no atendidos: {trabajos_no_atendidos}")
print(f"Promedio de espera: {promedio_espera:.2f} minutos")
