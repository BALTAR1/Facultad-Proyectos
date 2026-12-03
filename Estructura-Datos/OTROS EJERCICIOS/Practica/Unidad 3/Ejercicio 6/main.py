
from ColaEnlazada import Cola  # Importa la clase Cola
import random  # Para generar tiempos aleatorios

class Trabajo:
    __timepoimpression : int
    __timepollegada : int
    def __init__(self, tiempoimpresion, tiempollegada):
        self.__timepoimpression = tiempoimpresion  # Tiempo que tarda en imprimirse
        self.__timepollegada = tiempollegada      # Momento en que llega el trabajo
    def __str__(self):
        return f"Tiempo de impresión: {self.__timepoimpression} Tiempo de llegada: {self.__timepollegada}"
    def getTiempoImpresion(self):
        return self.__timepoimpression  # Devuelve el tiempo de impresión restante
    def getTiempoLlegada(self):
        return self.__timepollegada     # Devuelve el tiempo de llegada
    def setTiempoImpresion(self, tiempoimpresion):
        self.__timepoimpression = tiempoimpresion  # Actualiza el tiempo de impresión


if __name__ == '__main__':
    cola = Cola()  # Crea una cola para los trabajos
    frecuencia = 5  # Cada cuántos ciclos llega un trabajo nuevo
    tms = 60        # Tiempo máximo de simulación
    reloj = 0       # Simula el tiempo actual
    tiempomax= 5    # Tiempo máximo que la impresora dedica a un trabajo por ciclo
    ocupado = 0     # Indica si la impresora está ocupada y cuánto tiempo falta
    tiempoEsperaTotal = 0  # Acumula el tiempo de espera de todos los trabajos
    trabajosCompletados = 0
    trabajosNoCompletados = 0

    while reloj <= tms:
        if reloj % frecuencia == 0:
            tiempo = random.randint(1, 10)  # Genera un tiempo de impresión aleatorio
            trabajo = Trabajo(tiempo,reloj)  # Crea un nuevo trabajo
            cola.insertar(trabajo)           # Inserta el trabajo en la cola
            print(f"{trabajo}")
        if ocupado == 0 and not cola.vacio():  # Si la impresora está libre y hay trabajos
            trabajoActual = cola.suprimir()     # Toma el siguiente trabajo
            tiempoProceso = min(trabajoActual.getTiempoImpresion(), tiempomax)  # Tiempo a procesar
            tiempoEspera = reloj - trabajoActual.getTiempoLlegada()  # Calcula el tiempo de espera
            trabajoActual.setTiempoImpresion(trabajoActual.getTiempoImpresion() - tiempoProceso)  # Resta el tiempo procesado
            if trabajoActual.getTiempoImpresion() > 0:
                cola.insertar(trabajoActual)  # Si no terminó, lo reingresa a la cola
            else:
                tiempoEsperaTotal += tiempoEspera  # Suma el tiempo de espera
                trabajosCompletados += 1
                print(f"Se ha completado el trabajo {trabajoActual}\nTrabajos completados: {trabajosCompletados}\nTiempo total esperado: {tiempoEsperaTotal}\n")
            ocupado =  tiempoProceso  # Marca la impresora como ocupada
        else:
            reloj +=1  # Avanza el reloj si la impresora está ocupada
        if ocupado > 0:
            ocupado -= 1  # Disminuye el tiempo de ocupación
    while not cola.vacio():  # Al terminar, cuenta los trabajos no completados
        trabajosNoCompletados += 1
        cola.suprimir()
    promedio = tiempoEsperaTotal / trabajosCompletados  # Calcula el promedio de espera
    print(f"Promedio de tiempo de espera: {promedio}")
    print(f"Trabajos completados: {trabajosCompletados}")
    print(f"Trabajos no completados: {trabajosNoCompletados}")