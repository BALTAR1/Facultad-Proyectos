## Inciso b) Análisis de T(n) y orden de complejidad de la operación `elemento_anterior(elem)` en lista enlazada

### Explicación

La operación `elemento_anterior(elem)` recorre la lista enlazada desde la cabeza, elemento por elemento, hasta encontrar el nodo cuyo dato es igual a `elem`. En cada paso, compara el dato del nodo actual con el valor buscado y mantiene una referencia al nodo anterior. Si lo encuentra, devuelve el dato del nodo anterior; si no lo encuentra, o si es el primer elemento, devuelve `None`.

### Tiempo de ejecución T(n)

- **En el mejor caso:** El elemento buscado está al principio de la lista (primer nodo), por lo que solo se realiza una comparación.  
  T(1) = c₁ (constante).

- **En el peor caso:** El elemento buscado está al final de la lista, o no está presente. En este caso, se recorren los `n` elementos de la lista, realizando `n` comparaciones.  
  T(n) = c₂ × n  (donde c₂ es una constante por cada iteración).

### Orden de complejidad

El orden de complejidad de la operación es:
- **O(n)**

Esto significa que el tiempo de ejecución crece linealmente con la cantidad de elementos en la lista, ya que en el peor caso es necesario recorrer toda la lista para buscar el elemento.

---
**Conclusión:**  
La operación `elemento_anterior(elem)` sobre una lista enlazada simple tiene **complejidad O(n)**.