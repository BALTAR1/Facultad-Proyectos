from ImpresionSecuencial import colaSecuencial
from Trabajo import trabajo
import random

class simulacion:
    __num_trabajos = int
    __tiempo_max_impresion = int
    __tiempo_llegada_pt = int
    __tiempo_actual = int
    
    def __init__(self, num_trabajos, tiempo_max_impresion = 5, tiempo_llegada_pt = 5, ):
        self.__num_trabajos = num_trabajos
        self.__tiempo_max_impresion = tiempo_max_impresion
        self.__tiempo_llegada_pt = tiempo_llegada_pt
        
    def simular_impresora(self):
        
        cont_trabajos_no_atendidos = 0
        cont_tiempo_total_espera = 0
        cont_trabajos_impresos = 0
        
        for i in range(self.__num_trabajos):
            if self.