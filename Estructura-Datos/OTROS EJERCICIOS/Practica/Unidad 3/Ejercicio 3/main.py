from Pila import Pila  # Importa la clase Pila desde el archivo Pila.py

if __name__ == "__main__":  # Verifica que el script se está ejecutando directamente
    pila = Pila()  # Crea una instancia de la clase Pila
    factorial = 1  # Inicializa la variable factorial en 1
    elemento = int(input("Ingrese un numero: "))  # Solicita al usuario un número entero
    if elemento == 0:  # Si el número es 0
        print("El factorial de 0 es 1")  # Imprime el resultado directamente
    else:
        numero = elemento  # Guarda el número original para mostrarlo después
        while elemento > 0:  # Mientras el número sea mayor que 0
            pila.insertar(elemento)  # Inserta el número en la pila
            elemento -= 1  # Decrementa el número
        while pila.Vacio() == False:  # Mientras la pila no esté vacía
            factorial *= pila.Suprimir()  # Extrae el elemento de la pila y lo multiplica al factorial
        print("El factorial de", numero, "es", factorial)  # Muestra el resultado final