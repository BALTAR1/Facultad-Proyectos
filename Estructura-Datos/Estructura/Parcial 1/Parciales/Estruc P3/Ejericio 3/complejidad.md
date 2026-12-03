## Inciso b) Análisis de T(n) y orden de complejidad de la operación `Buscar_elemento()` en lista secuencial

### Explicación

La operación `Buscar_elemento()` recorre la lista secuencial (array) desde el inicio hasta encontrar el elemento, o hasta llegar al final de la lista. En cada paso, compara el elemento actual con el valor buscado.

### Tiempo de ejecución T(n)

- **En el mejor caso:** El elemento buscado está en la primera posición.  
  T(1) = c₁ (constante).

- **En el peor caso:** El elemento está al final de la lista o no se encuentra.  
  En este caso, se recorren los `n` elementos de la lista, realizando `n` comparaciones.  
  T(n) = c₂ × n, donde c₂ es una constante por cada comparación.

### Orden de complejidad

El orden de complejidad de la operación es:
- **O(n)**

Esto significa que el tiempo de ejecución crece linealmente con la cantidad de elementos en la lista, ya que en el peor caso es necesario recorrer todos los elementos para buscar el valor.

---

**Conclusión:**  
La operación `Buscar_elemento()` sobre una lista secuencial tiene **complejidad O(n)**.