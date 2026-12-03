class MonticuloBin:
    def __init__(self):
        self.monticulo = []  # Inicializa una lista vacía para almacenar el montículo

    def padre(self, i):
        return (i - 1) // 2  # Calcula el índice del nodo padre

    def hijo_izquierdo(self, i):
        return 2 * i + 1  # Calcula el índice del hijo izquierdo

    def hijo_derecho(self, i):
        return 2 * i + 2  # Calcula el índice del hijo derecho

    def insertar(self, clave):
        self.monticulo.append(clave)  # Agrega la clave al final del montículo
        self._flotar(len(self.monticulo) - 1)  # Ajusta la posición de la nueva clave

    def _flotar(self, i):
        while i > 0 and self.monticulo[i] < self.monticulo[self.padre(i)]: # Mientras el índice no sea la raíz y el valor actual sea menor que el de su padre
            self.monticulo[i], self.monticulo[self.padre(i)] = self.monticulo[self.padre(i)], self.monticulo[i] # Intercambia el valor actual con su padre
            i = self.padre(i)  # Actualiza el índice para continuar subiendo en el árbol

    def eliminar_minimo(self):
        if len(self.monticulo) == 0:  # Si el montículo está vacío
            return None  # No hay elementos que eliminar, retorna None
        if len(self.monticulo) == 1:  # Si el montículo tiene solo un elemento
            return self.monticulo.pop()  # Elimina y retorna ese único elemento

        min_valor = self.monticulo[0]  # Guarda el valor mínimo (raíz)
        # Mueve el último elemento a la raíz y elimina el último
        self.monticulo[0] = self.monticulo.pop()
        self._hundir(0)  # Ajusta la posición del nuevo valor en la raíz
        return min_valor  # Retorna el valor mínimo eliminado

    def _hundir(self, i):
        tam = len(self.monticulo)  # Tamaño actual del montículo
        while True:
            izq = self.hijo_izquierdo(i)  # Calcula el índice del hijo izquierdo
            der = self.hijo_derecho(i)  # Calcula el índice del hijo derecho
            menor = i  # Inicializa el menor como el índice actual

            # Si el hijo izquierdo existe y es menor que el valor actual
            if izq < tam and self.monticulo[izq] < self.monticulo[menor]:
                menor = izq  # Actualiza menor al índice del hijo izquierdo
            # Si el hijo derecho existe y es menor que el valor actual
            if der < tam and self.monticulo[der] < self.monticulo[menor]:
                menor = der  # Actualiza menor al índice del hijo derecho
            if menor == i:  # Si el índice menor sigue siendo el actual
                break  # El valor está en la posición correcta, se detiene el ajuste

            # Intercambia el valor actual con el menor de los hijos
            self.monticulo[i], self.monticulo[menor] = self.monticulo[menor], self.monticulo[i]
            i = menor  # Actualiza el índice para continuar hundiendo si es necesario


if __name__ == '__main__':
    monticulo = MonticuloBin()
    # Pruebas de inserción
    monticulo.insertar(5)
    monticulo.insertar(3)
    monticulo.insertar(8)
    monticulo.insertar(1)  # Agrego un valor más pequeño para verificar que se coloque en la raíz

    # Prueba para verificar el estado actual del montículo
    print("Montículo después de inserciones:", monticulo.monticulo)  # Debería estar ordenado como un min-montículo

    # Pruebas de eliminación
    print(monticulo.eliminar_minimo())  # Salida esperada: 1 (mínimo)
    print(monticulo.eliminar_minimo())  # Salida esperada: 3
    print(monticulo.eliminar_minimo())  # Salida esperada: 5
    print(monticulo.eliminar_minimo())  # Salida esperada: 8
    print(monticulo.eliminar_minimo())  # Salida esperada: None (montículo vacío)



""" insertar: Añade un valor al final y lo ajusta hacia arriba si es necesario.
    eliminar_minimo: Saca el valor mínimo (raíz) y ajusta la estructura con _hundir.
    _flotar: Mueve un elemento hacia arriba para mantener el orden.
    _hundir: Mueve un elemento hacia abajo hasta encontrar su posición correcta.
    
    Conceptos Clave en Montículos Binarios

Un montículo binario (o heap) tiene dos propiedades fundamentales:
    Propiedad de estructura: Debe ser un árbol binario completo o semicompleto (todos los niveles están llenos excepto el último, que se completa de izquierda a derecha).
    Propiedad de orden: En un min-montículo, el valor de cada nodo es menor o igual al de sus hijos; en un max-montículo, es mayor o igual al de sus hijos.

Operaciones Básicas y los Términos "Flotar" y "Hundir"
Para mantener estas propiedades después de insertar o eliminar un elemento, se utilizan técnicas de "ajuste" o "reordenamiento":

Inserción:
    Cuando agregas un nuevo elemento, lo colocas al final del montículo para mantener la estructura completa. Luego, comparas este elemento con su nodo padre y, si es menor (en un min-montículo), 
    "sube" intercambiando posiciones con su padre. Esto es lo que se llama flotar (o "sift-up" en inglés). Se repite el proceso hasta que el nuevo elemento esté en su posición correcta.

Eliminar mínimo (en un min-montículo):

    Elimina el elemento en la raíz (el mínimo en el caso de un min-montículo) y mueve el último elemento a la raíz para mantener la estructura.
    Luego, este elemento "baja" comparándose con sus hijos para encontrar su lugar correcto. Esto es lo que se llama hundir (o "sift-down" en inglés).
    Se repite el proceso hasta que el elemento cumpla con la propiedad de orden con respecto a sus hijos.

Relación con la Teoría
En teoría, estas operaciones simplemente garantizan que el montículo siga siendo un árbol binario completo y que cumpla la propiedad de orden. Los términos "hundir" y "flotar" 
solo describen cómo se reorganizan los elementos para restaurar la estructura."""