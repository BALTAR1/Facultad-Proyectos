from classPila import Pila

def main():
    # Solicitar datos al usuario
    print("=== Simulación de Cajeros para Pago de Haberes ===")
    minutos_total = int(input("Ingrese la cantidad de horas de simulación: ")) * 60
    frecuencia_llegada = int(input("Ingrese la frecuencia de llegada de pensionados (en minutos): "))
    tiempo_cajero1 = int(input("Ingrese el tiempo de atención del Cajero 1 (en minutos): "))
    tiempo_cajero2 = int(input("Ingrese el tiempo de atención del Cajero 2 (en minutos): "))

    fila = Pila()  # Pila para la fila de pensionados

    tiempo_libre_c1 = 0
    tiempo_libre_c2 = 0
    atendidos_c1 = 0
    atendidos_c2 = 0

    # Simulación minuto a minuto
    for minuto in range(minutos_total):
        # Cada 'frecuencia_llegada' minutos llega un pensionado
        if minuto % frecuencia_llegada == 0:
            nombre_pens = input(f"Ingrese nombre o dato para el pensionado que llegó en el minuto {minuto}: ")
            fila.insertar(nombre_pens)

        # Cajero 1 atiende si está libre y hay gente
        if tiempo_libre_c1 == 0 and not fila.vacia():
            pensionado = fila.suprimir()
            print(f"Cajero 1 atiende a {pensionado} (minuto {minuto})")
            atendidos_c1 += 1
            tiempo_libre_c1 = tiempo_cajero1

        # Cajero 2 atiende si está libre y hay gente
        if tiempo_libre_c2 == 0 and not fila.vacia():
            pensionado = fila.suprimir()
            print(f"Cajero 2 atiende a {pensionado} (minuto {minuto})")
            atendidos_c2 += 1
            tiempo_libre_c2 = tiempo_cajero2

        # Descontar tiempo de atención de los cajeros
        if tiempo_libre_c1 > 0:
            tiempo_libre_c1 -= 1
        if tiempo_libre_c2 > 0:
            tiempo_libre_c2 -= 1

    print("\n=== Resultados ===")
    print(f"Cajero 1 atendió a {atendidos_c1} pensionados.")
    print(f"Cajero 2 atendió a {atendidos_c2} pensionados.")
    print(f"Quedaron {fila.cantidad()} pensionados sin atender en la pila.")

if __name__ == "__main__":
    main()