import random

# Clase ColaSecuencial
class ColaSecuencial:
    def __init__(self, capacidad):
        self.__capacidad = capacidad           
        self.__dato = [None] * capacidad
        self.__cabeza = 0
        self.__final = 0
        self.__tamano = 0

    def vacia(self):
        return self.__tamano == 0

    def insertar(self, x):
        if self.__tamano == self.__capacidad:
            raise Exception("Cola llena")
        self.__dato[self.__final] = x
        self.__final = (self.__final + 1) % self.__capacidad
        self.__tamano += 1

    def suprimir(self):
        if self.vacia():
            raise Exception("Cola vacía")
        x = self.__dato[self.__cabeza]
        self.__cabeza = (self.__cabeza + 1) % self.__capacidad
        self.__tamano -= 1
        return x

# Clase Trabajo
class Trabajo:
    def __init__(self, tiempo_impresion):
        self.tiempo_impresion = tiempo_impresion
        self.tiempo_espera = 0

# Función para simular la impresora
def simular_impresora(num_trabajos, capacidad_cola, tiempo_max_proceso=5, intervalo_llegada=5):
    cola = ColaSecuencial(capacidad_cola)
    tiempo_total_espera = 0
    trabajos_impresos = 0
    trabajos_no_atendidos = 0
    tiempo_actual = 0

    for i in range(num_trabajos):
        # Simular la llegada del siguiente trabajo
        tiempo_actual += intervalo_llegada
        tiempo_impresion = random.randint(1, 10)
        trabajo = Trabajo(tiempo_impresion)

        # Intentar insertar el trabajo en la cola
        try:
            cola.insertar(trabajo)
        except Exception:
            trabajos_no_atendidos += 1
            continue

        # Procesar trabajos en la impresora
        if not cola.vacia():
            trabajo_actual = cola.suprimir()
            if trabajo_actual.tiempo_impresion > tiempo_max_proceso:
                # El trabajo no se termina y vuelve a la cola con el tiempo restante
                trabajo_actual.tiempo_impresion -= tiempo_max_proceso
                trabajo_actual.tiempo_espera += tiempo_actual
                try:
                    cola.insertar(trabajo_actual)
                except Exception:
                    trabajos_no_atendidos += 1
            else:
                # El trabajo se imprime completamente
                tiempo_total_espera += tiempo_actual - trabajo_actual.tiempo_espera
                trabajos_impresos += 1

    trabajos_no_atendidos += cola._ColaSecuencial__tamano  # Añadir los trabajos restantes en la cola

    # Calcular el promedio de espera
    promedio_espera = tiempo_total_espera / trabajos_impresos if trabajos_impresos > 0 else 0

    return trabajos_no_atendidos, promedio_espera


num_trabajos = 10  # Número de trabajos a simular
capacidad_cola = 10  # Capacidad de la cola

# Ejecutar la simulación
trabajos_no_atendidos, promedio_espera = simular_impresora(num_trabajos, capacidad_cola)

# Mostrar los resultados
print(f"Cantidad de trabajos que quedaron sin atender: {trabajos_no_atendidos}")
print(f"Promedio de espera de los trabajos impresos: {promedio_espera:.2f} minutos")
