
from simulacion import simular_impresora

def main():
    
    num_trabajos = 20  # Número de trabajos a simular
    capacidad_cola = 10  # Capacidad de la cola

    trabajos_no_atendidos, promedio_espera = simular_impresora(num_trabajos, capacidad_cola)

    print(f"Cantidad de trabajos que quedaron sin atender: {trabajos_no_atendidos}")
    print(f"Promedio de espera de los trabajos impresos: {promedio_espera:.2f} minutos")

if __name__ == "__main__":
    main()
