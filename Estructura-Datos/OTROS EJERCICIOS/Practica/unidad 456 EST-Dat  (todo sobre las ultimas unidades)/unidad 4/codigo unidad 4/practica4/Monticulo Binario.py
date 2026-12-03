class Montículo:
    def __init__(self):
        self.arreglo = [None]  # Iniciamos con None en el índice 0
        self.contador = 0

    def insertar(self, valor):
        self.contador += 1
        self.arreglo.append(valor)  # Insertamos el nuevo valor al final del arreglo
        i = self.contador
        # Subimos el nuevo valor si es menor que su padre
        while i > 1 and self.arreglo[i] < self.arreglo[i // 2]:
            # Intercambiamos el valor actual con el de su padre
            self.arreglo[i], self.arreglo[i // 2] = self.arreglo[i // 2], self.arreglo[i]
            i //= 2

    def eliminar_minimo(self):
        if self.contador == 0:
            return None
        # Guardamos el valor mínimo (raíz del montículo)
        minimo = self.arreglo[1]
        # Movemos el último valor al primer lugar
        self.arreglo[1] = self.arreglo[self.contador]
        self.arreglo.pop()  # Eliminamos el último elemento
        self.contador -= 1
        i = 1
        # Bajamos el valor hasta que se restablezca la propiedad del montículo
        while (2 * i) <= self.contador:
            menor_hijo = 2 * i
            if (2 * i + 1) <= self.contador and self.arreglo[2 * i + 1] < self.arreglo[2 * i]:
                menor_hijo = 2 * i + 1
            # Intercambiamos si el hijo es menor que el valor actual
            if self.arreglo[i] > self.arreglo[menor_hijo]:
                self.arreglo[i], self.arreglo[menor_hijo] = self.arreglo[menor_hijo], self.arreglo[i]
                i = menor_hijo
            else:
                break
        return minimo

if __name__ == "__main__":
    monticulo = Montículo()

    # Insertar valores en el montículo
    valores = [5, 3, 8, 1, 9, 2]
    print("Insertando valores:", valores)
    for valor in valores:
        monticulo.insertar(valor)
        print("Montículo después de insertar", valor, ":", monticulo.arreglo[1:])

    # Eliminar el mínimo varias veces y mostrar el estado del montículo
    print("\nEliminando los mínimos:")
    while monticulo.contador > 0:
        minimo = monticulo.eliminar_minimo()
        print("Mínimo eliminado:", minimo)
        print("Montículo después de eliminar el mínimo:", monticulo.arreglo[1:])

