import random
#direccionamiento abierto
class TablaHash:
    def __init__(self, cant):
        self.__cant = cant
        self.tabla = [None] * cant
        self.colisiones = 0
    
    def funcion_hash(self, clave):
        return clave % self.__cant

    def insertar(self, clave):
        indice = self.funcion_hash(clave)
        original = indice
        
        while self.tabla[indice] is not None:
            indice = (indice + 1) % self.__cant  # Prueba Lineal
            if indice == original:
                print("Tabla llena.")  # Tabla llena
                return False
        self.tabla[indice] = clave
        return True

    def buscar(self, clave):
        indice = self.funcion_hash(clave)
        original = indice
        pasos = 0
        while self.tabla[indice] is not None:
            pasos += 1
            if self.tabla[indice] == clave:
                return pasos  # Pasos para encontrar la clave
            indice = (indice + 1) % self.__cant
            if indice == original:
                break
        return pasos  # Pasos si no se encontró

    def calcular_promedio_longitud_secuencia(self, claves):
        total_pasos = sum(self.buscar(clave) for clave in claves)
        return total_pasos / len(claves)

# Generar números aleatorios
def generar_claves_aleatorias(n):
    numeros = [random.randint(1, 1000) for _ in range(1000)]
    return numeros

if __name__ == "__main__":
    claves = generar_claves_aleatorias(1000)

    # Tabla no primo
    tabla_no_primo = TablaHash(1000)
    for clave in claves:
        tabla_no_primo.insertar(clave)
    promedio_no_primo = tabla_no_primo.calcular_promedio_longitud_secuencia(claves)
    print(f"Promedio (Tabla no prima): {promedio_no_primo}")

    # Tabla primo
    tabla_primo = TablaHash(997)
    for clave in claves:
        tabla_primo.insertar(clave)
    promedio_primo = tabla_primo.calcular_promedio_longitud_secuencia(claves)
    print(f"Promedio (Tabla prima): {promedio_primo}")
