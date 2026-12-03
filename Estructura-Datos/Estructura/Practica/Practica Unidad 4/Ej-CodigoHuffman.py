# Clase Nodo para el árbol de Huffman
class Nodo:
    def __init__(self, caracter, frecuencia):
        self.caracter = caracter
        self.frecuencia = frecuencia
        self.izquierda = None
        self.derecha = None

    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia

# Función para calcular la frecuencia de caracteres en el archivo
def calcular_frecuencia(archivo):
    frecuencias = []
    caracteres = []
    
    with open(archivo, 'r') as f:
        contenido = f.read()
        for caracter in contenido:
            if caracter in caracteres:
                indice = caracteres.index(caracter)
                frecuencias[indice] += 1
            else:
                caracteres.append(caracter)
                frecuencias.append(1)
    
    return [(caracteres[i], frecuencias[i]) for i in range(len(caracteres))]

# Función para construir el árbol de Huffman sin heapq
def construir_arbol(frecuencias):
    # Crear una lista de nodos
    nodos = [Nodo(c, f) for c, f in frecuencias]
    
    # Construir el árbol de Huffman
    while len(nodos) > 1:
        # Ordenar la lista de nodos según la frecuencia
        nodos.sort(key=lambda x: x.frecuencia)
        
        # Tomar los dos nodos con menor frecuencia
        nodo1 = nodos.pop(0)
        nodo2 = nodos.pop(0)
        
        # Crear un nuevo nodo combinando las frecuencias
        nodo_combinado = Nodo(nodo1.caracter + nodo2.caracter, nodo1.frecuencia + nodo2.frecuencia)
        nodo_combinado.izquierda = nodo1
        nodo_combinado.derecha = nodo2
        
        # Añadir el nuevo nodo a la lista
        nodos.append(nodo_combinado)
    
    # El último nodo es la raíz del árbol
    return nodos[0]

# Función para generar los códigos de Huffman a partir del árbol
def generar_codigos(nodo, codigo="", codigos={}):
    # Si el nodo es hoja (no tiene hijos), es un caracter individual
    if nodo.izquierda is None and nodo.derecha is None:
        codigos[nodo.caracter] = codigo #codigos['A'] = "00"
    else:
        # Generamos recursivamente los códigos para los hijos izquierdo y derecho
        generar_codigos(nodo.izquierda, codigo + "0", codigos)
        generar_codigos(nodo.derecha, codigo + "1", codigos)
    return codigos

# Función para comprimir el archivo utilizando los códigos de Huffman
def comprimir(archivo, codigos):
    with open(archivo, 'r') as f:
        contenido = f.read()

    contenido_comprimido = ''.join(codigos[caracter] for caracter in contenido)

    with open("archivo_comprimido.txt", 'w') as f:
        f.write(contenido_comprimido)

# Función principal
def main():
    archivo = "archivo.txt"
    frecuencias = calcular_frecuencia(archivo)
    arbol_huffman = construir_arbol(frecuencias)
    codigos_huffman = generar_codigos(arbol_huffman)
    comprimir(archivo, codigos_huffman)

if __name__ == "__main__":
    main()
