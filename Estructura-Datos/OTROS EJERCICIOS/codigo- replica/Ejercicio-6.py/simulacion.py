# simulacion.py

import random
from cola_secuencial import ColaSecuencial
from trabajo import Trabajo

def simular_impresora(num_trabajos, capacidad_cola, tiempo_max_proceso=5, intervalo_llegada=5):
    cola = ColaSecuencial(capacidad_cola)
    tiempo_total_espera = 0
    trabajos_impresos = 0
    trabajos_no_atendidos = 0
    tiempo_actual = 0

    for i in range(num_trabajos):
        tiempo_actual += intervalo_llegada
        tiempo_impresion = random.randint(1, 10)
        trabajo = Trabajo(tiempo_impresion)

        try:
            cola.insertar(trabajo)
        except Exception:
            trabajos_no_atendidos += 1
            continue

        if not cola.vacia():
            trabajo_actual = cola.suprimir()
            if trabajo_actual.tiempo_impresion > tiempo_max_proceso:
                trabajo_actual.tiempo_impresion -= tiempo_max_proceso
                trabajo_actual.tiempo_espera += tiempo_actual
                try:
                    cola.insertar(trabajo_actual)
                except Exception:
                    trabajos_no_atendidos += 1
            else:
                tiempo_total_espera += tiempo_actual - trabajo_actual.tiempo_espera
                trabajos_impresos += 1

    trabajos_no_atendidos += cola._ColaSecuencial__tamano

    promedio_espera = tiempo_total_espera / trabajos_impresos if trabajos_impresos > 0 else 0

    return trabajos_no_atendidos, promedio_espera
