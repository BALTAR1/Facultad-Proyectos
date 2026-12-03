class MonticuloSimple:
    def __init__(self):
        self.monticulo = []

    def insertar(self, valor):
        self.monticulo.append(valor)
        self.monticulo.sort()  # Ordena la lista después de cada inserción

    def eliminar_minimo(self):
        if self.monticulo:
            return self.monticulo.pop(0)  # Elimina y retorna el menor
        return None

if __name__ == '__main__':

    monticulo = MonticuloSimple()
    monticulo.insertar(5)
    monticulo.insertar(3)
    monticulo.insertar(8)
    monticulo.insertar(1)
    monticulo.insertar(7)
    monticulo.insertar(9)

    print("El mínimo es:", monticulo.eliminar_minimo())  # Salida: 1
    print("Montículo:", monticulo.monticulo)  # Salida ordenada
