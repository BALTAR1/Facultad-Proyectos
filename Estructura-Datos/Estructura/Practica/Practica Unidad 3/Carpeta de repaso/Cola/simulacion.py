class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None  # Apunta al siguiente nodo

class Cola:
    def __init__(self):
        self.pr = None  # Puntero al primer nodo
        self.ul = None  # Puntero al último nodo
        self.cant = 0   # Contador de elementos en la cola

    def vacio(self):
        return self.cant == 0

    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        if self.vacio():
            self.pr = nuevo_nodo  # La cola estaba vacía
            self.ul = nuevo_nodo
        else:
            self.ul.siguiente = nuevo_nodo  # Enlaza el nuevo nodo al final
            self.ul = nuevo_nodo  # Actualiza el puntero al último nodo
        self.cant += 1

    def suprimir(self):
        if self.vacio():
            print("La cola está vacía")
            return None
        valor = self.pr.valor  # Toma el valor del primer nodo
        self.pr = self.pr.siguiente  # Mueve el puntero al siguiente nodo
        self.cant -= 1
        if self.vacio():  # Si la cola queda vacía, actualiza el último nodo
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

def simulacion_atencion():
    cola = Cola()  # Creamos la cola
    tiempo_total = 300  # 5 horas en minutos
    tiempo_atencion = 15  # Tiempo de atención de cada solicitante en minutos
    tiempo_llegada = 10  # Tiempo entre la llegada de nuevos solicitantes en minutos

    tiempo_actual = 0
    solicitantes_atendidos = 0
    numero_solicitante = 1

    # Simulación del proceso de atención
    while tiempo_actual < tiempo_total:
        # Llegada de solicitantes cada 10 minutos
        if tiempo_actual % tiempo_llegada == 0:
            cola.insertar(numero_solicitante)  # Encola un nuevo solicitante
            print(f"Solicitante {numero_solicitante} llegó a las {tiempo_actual} minutos")
            numero_solicitante += 1

        # Atención de solicitantes cada 15 minutos si la cola no está vacía
        if tiempo_actual % tiempo_atencion == 0 and not cola.vacio():
            atendido = cola.suprimir()  # Atiende al primer solicitante
            solicitantes_atendidos += 1
            print(f"Solicitante {atendido} atendido a las {tiempo_actual} minutos")

        tiempo_actual += 1

    print(f"Solicitantes atendidos: {solicitantes_atendidos}")

# Ejecutar la simulación
simulacion_atencion()
