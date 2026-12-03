from ListaSecuencial import listaSecuencial

def main():
    lista = listaSecuencial(tamaño=10)
    print("Inserte valores enteros (finalizar con -1):")
    while not lista.llena():
        try:
           valor = int(input("Ingrese un numero:"))
           if valor == -1:
               break
           lista.insertar_elemento(valor)
           lista.mostrar()
        except ValueError:
           print("Por favor, ingrese un número entero válido.")
    print("Lista final ordenada:")
    lista.mostrar()
if __name__ == "__main__":
    main()