class TablaHash:
    def __init__(self, tamaño):
        self.tamaño = tamaño
        self.tabla = [None] * tamaño

    # Función hash de Extracción: extrae los últimos dos dígitos de la clave
    def funcion_hash_extraccion(self, clave):
        # Suponiendo que la clave es un número de DNI (ejemplo: 12345678)
        # Tomamos los últimos 2 dígitos
        return int(str(clave)[-2:]) % self.tamaño

    # Método para insertar una clave en la tabla usando prueba lineal
    def insertar_clave(self, clave):
        indice = self.funcion_hash_extraccion(clave)
       
        while self.tabla[indice] is not None: # Proceso de prueba lineal para encontrar un espacio vacío
            if self.tabla[indice] == clave:  # Si el índice actual tiene la misma clave, la clave ya está insertada
                print(f"La clave {clave} ya existe en el índice {indice}")
                return
            indice = (indice + 1) % self.tamaño
        self.tabla[indice] = clave # Insertar la clave en el índice encontrado
        print(f"Clave {clave} insertada en el índice {indice}")

    def mostrar_tabla(self):
        print("Tabla Hash Completa:")
        for i, clave in enumerate(self.tabla):
            print(f"Índice {i}: {clave}")
            if i % 100 == 0:  # Pausar cada 100 líneas
                input("Presiona Enter para continuar...")


# Ejemplo de uso
if __name__ == "__main__":
    
    tamaño_tabla = int(2500 // 0.7) # Por ejemplo, tamaño de tabla para el direccionamiento abierto   2500/0.75= 3333
    tabla_hash = TablaHash(tamaño_tabla)

    # Insertar claves en la tabla
    tabla_hash.insertar_clave(12345678)
    tabla_hash.insertar_clave(87654321)
    tabla_hash.insertar_clave(11223344)
    tabla_hash.insertar_clave(55667788)

    # Mostrar la tabla hash
    tabla_hash.mostrar_tabla()
