class Nodo:
    def __init__(self, dato=None):
        self.__dato = dato  
        self.__siguiente = None  

    def cargar_dato(self, dato):
        self.__dato = dato

    def obtener_dato(self):
        return self.__dato

    def cargar_siguiente(self, siguiente_nodo):
        self.__siguiente = siguiente_nodo

    def obtener_siguiente(self):
        return self.__siguiente


class Cola:
    def __init__(self):
        self.__cabeza = None  
        self.__ultimo = None  
    
    def vacia(self):
        return self.__cabeza is None
    
    def inserta(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.vacia():
            self.__cabeza = nuevo_nodo
        else:
            self.__ultimo.cargar_siguiente(nuevo_nodo)
        self.__ultimo = nuevo_nodo
    
    def suprimir(self):
        if self.vacia():
            return None 
        else:
            dato = self.__cabeza.obtener_dato()
            self.__cabeza = self.__cabeza.obtener_siguiente()
            if self.__cabeza is None:
                self.__ultimo = None
            return dato
    
    def recuperar(self):
        if self.vacia():
            return None
        return self.__cabeza.obtener_dato()

    def recorrer(self):
        actual = self.__cabeza
        while actual is not None:
            print(actual.obtener_dato())
            actual = actual.obtener_siguiente()

def simular_atencion():
    cola_ipv = Cola()  # Inicializamos la cola
    tiempo_total = 300  # 5 horas en minutos 
    tiempo_atencion = 15  # Tiempo de atención por solicitante
    tiempo_llegada = 10  # Frecuencia de llegada de los solicitantes
    tiempo_empleado_disponible = 0  # Cuándo estará disponible el empleado para el siguiente cliente
    tiempos_espera = []  # Para almacenar el tiempo de espera de cada solicitante
 
    # Simulamos minuto a minuto
    for minuto in range(tiempo_total):
        # Cada 10 minutos llega un nuevo solicitante
        if minuto % tiempo_llegada == 0:
            cola_ipv.inserta(minuto)  # Insertamos el tiempo de llegada del solicitante

        # Cada 15 minutos el empleado atiende a un solicitante
        if minuto >= tiempo_empleado_disponible and not cola_ipv.vacia():
            tiempo_llegada_solicitante = cola_ipv.suprimir()
            tiempo_espera = minuto - tiempo_llegada_solicitante # Calculamos cuánto tiempo esperó el solicitante
            tiempos_espera.append(tiempo_espera)
            tiempo_empleado_disponible = minuto + tiempo_atencion  # El empleado atenderá de nuevo en 15 minutos

    # Al final de la simulación, atendemos los solicitantes que aún están en la cola
    while not cola_ipv.vacia():
        tiempo_llegada_solicitante = cola_ipv.suprimir()
        tiempo_espera = tiempo_total - tiempo_llegada_solicitante  # Calculamos el tiempo de espera restante
        tiempos_espera.append(tiempo_espera)

    # Devolvemos el tiempo máximo de espera
    if tiempos_espera:
        return max(tiempos_espera)
    else:
        return 0
if __name__=='__main__':
    print("el tiempo maximo de espera fue de",simular_atencion(),"minutos")  # Imprime el tiempo máximo de espera de los solicitantes
    
    