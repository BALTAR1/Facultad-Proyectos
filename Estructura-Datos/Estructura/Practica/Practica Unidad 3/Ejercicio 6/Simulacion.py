import random
import time
from Trabajo import trabajo
from Impresora import colaImpresion

class simulacion:
    cola_impresion = colaImpresion()
    trabajos_sin_atender = 0
    tiempo_espera = 0
    tiempo_inicio = time.time()
    
    for i in range(60):
        if i % 5 == 0:
            tiempo_impresion = random.randint(1,10)
            cola_impresion.insertar(trabajo(tiempo_impresion))
            
        if not cola_impresion.vacia():
            trabajo = cola_impresion.suprimir()
            if tiempo_impresion > 5:
                trabajo