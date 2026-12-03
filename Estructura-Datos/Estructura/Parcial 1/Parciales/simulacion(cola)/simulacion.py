import random
C = []                # Cola de clientes, donde se almacena el tiempo de llegada de cada cliente
llegado = 2           # Intervalo de tiempo entre posibles llegadas de clientes
colero = 5            # Tiempo de atención por cliente (cuando alguien está siendo atendido)
t_simulacion = 240    # Tiempo total de simulación (hasta dónde avanza el reloj)
Reloj = 0             # Reloj de simulación, avanza de 1 en 1 unidad de tiempo
Cont = 0              # Contador de clientes atendidos
acumulado = 0         # Acumulador del tiempo total de espera de los clientes atendidos

while Reloj < t_simulacion:
    # Simula la llegada de clientes con cierta probabilidad
    num = random.randint(0, 10)
    # Si es momento de llegada y la condición aleatoria se cumple, un cliente llega
    if Reloj % llegado == 0 and num <= 1:
        C.append(Reloj)  # Se agrega a la cola el instante de llegada del cliente

    # Si hay clientes en la cola y el servidor está libre, se atiende un cliente
    if colero == 0 and len(C) > 0:
        cliente = C.pop(0)      # Se toma el primer cliente en la cola
        t_espera = Reloj - cliente  # Se calcula su tiempo de espera
        acumulado += t_espera   # Se suma al acumulador de tiempo de espera
        Cont += 1               # Se incrementa el contador de atendidos
        colero = 5              # Se reinicia el tiempo de atención para el siguiente cliente
    else:
        Reloj += 1              # Avanza el reloj de simulación
        if colero > 0:
            colero -= 1         # Si hay atención en curso, reduce el tiempo restante

# Al acabar el tiempo de simulación, los que quedan en la cola no son atendidos
while len(C) > 0:
    cliente = C.pop(0)
    # (En este código, solo se cuentan los no atendidos, no se calcula su espera)

# Resultados finales
print("La cantidad de clientes no atendidos:", len(C))
if Cont > 0:
    print("El tiempo promedio de espera de clientes no atendidos:", acumulado / Cont)
else:
    print("No se atendió a ningún cliente.")