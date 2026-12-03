"""
main.py
Implementa el juego de las Torres de Hanoi usando las pilas enlazadas.
Inicializa las torres, muestra su estado y permite al usuario mover discos entre ellas siguiendo las reglas del juego.
El ciclo principal termina cuando la tercera torre está llena, mostrando un mensaje de victoria.
"""

from ClasePila import pilaEnlazada

# Función principal del juego

def main():
   # Se crean tres pilas, cada una representa una torre del juego
   torre1 = pilaEnlazada()   # Torre 1: donde se colocan inicialmente todos los discos
   torre2 = pilaEnlazada()   # Torre 2: torre auxiliar
   torre3 = pilaEnlazada()   # Torre 3: torre destino
   # Se insertan los discos en la torre 1, del más grande (4) al más pequeño (1)
   torre1.insertar(4)        # Disco más grande
   torre1.insertar(3)        # Disco mediano
   torre1.insertar(2)        # Disco pequeño
   torre1.insertar(1)        # Disco más pequeño
   torres = [torre1, torre2, torre3] # Lista que agrupa las tres torres para facilitar el acceso

   print("El estado de las torres es:")
   # Muestra el estado inicial de las torres
   for i in range(3):
      print(f"Torre {i+1}", end=": ")
      for dato in torres[i]: # Itera sobre cada disco en la torre
         print(dato, end=" ") # Imprime el valor del disco
      print() # Salto de línea al final de cada torre

   # Bucle principal: se repite hasta que la torre 3 esté llena (tenga todos los discos)
   while not torre3.llena():
      # Solicita al usuario de qué torre quiere sacar un disco
      sacar = int(input("Escriba la torre de la que desea sacar un disco: "))
      disco = torres[sacar-1].suprimir() # Elimina el disco superior de la torre seleccionada
      if disco != None: # Si había disco para sacar
         # Solicita al usuario en qué torre quiere poner el disco
         poner = int(input("Escriba la torre de la que desea poner un disco: "))
         aux = torres[poner-1].suprimir() # Saca el disco superior de la torre destino (si hay)
         if aux == None: # Si la torre destino está vacía
            torres[poner-1].insertar(disco) # Coloca el disco en la torre destino
         elif aux > disco: # Si el disco destino es más grande que el que se quiere poner
            torres[poner-1].insertar(aux)   # Vuelve a poner el disco destino
            torres[poner-1].insertar(disco) # Coloca el disco movido
         else: # Si el disco que se quiere poner es más grande que el que está en la torre destino
            print("El disco no puede ser colocado en la torre porque es mayor que el que hay en ella")
            torres[sacar-1].insertar(disco) # Regresa el disco a la torre original
            torres[poner-1].insertar(aux)   # Regresa el disco destino
      else:
         print("No hay discos en la torre") # Mensaje si la torre está vacía
      # Muestra el estado actual de las torres después de cada movimiento
      print("El estado de las torres es:")
      for i in range(3):
         print(f"Torre {i+1}", end=": ")
         for dato in torres[i]:
            print(dato, end=" ")
         print()
   print("GANASTE!!!") # Mensaje de victoria cuando la torre 3 está llena

# Punto de entrada del programa
if __name__ == "__main__":
   main()