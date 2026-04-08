# Función stats: calcula estadísticas básicas como el mínimo, máximo, media, moda y mediana
def stats(lst):
    min = None
    max = None
    freq = {}
    
    # Calcular el mínimo y el máximo
    for i in lst:
        if min is None or i < min:
            min = i
        if max is None or i > max:
            max = i
        
        # Calcular la frecuencia de cada número
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1
    
    # Calcular la mediana
    lst_sorted = sorted(lst)
    if len(lst_sorted) % 2 == 0:
        middle = len(lst_sorted) // 2
        median = (lst_sorted[middle] + lst_sorted[middle - 1]) / 2
    else:
        median = lst_sorted[len(lst_sorted) // 2]
    
    # Calcular la moda
    mode_times = None
    for i in freq.values():
        if mode_times is None or i > mode_times:
            mode_times = i
    
    mode = []
    for (num, count) in freq.items():
        if count == mode_times:
            mode.append(num)
    
    # Mostrar los resultados
    print("list = " + str(lst))
    print("min = " + str(min))
    print("max = " + str(max))
    print("median = " + str(median))
    print("mode(s) = " + str(mode))

# Casos de prueba para lograr cobertura de código completa
def test():
    # Caso 1: Lista con elementos repetidos, para verificar moda
    print("Prueba 1: Lista con elementos repetidos (frecuencia)")
    stats([1, 2, 2, 3, 4])  # Mode debe ser 2
    print("\n")
    
    # Caso 2: Lista con un número par de elementos, para cubrir la condición de mediana
    print("Prueba 2: Lista con número par de elementos (mediana)")
    stats([1, 2, 3, 4])  # Median debe ser 2.5
    print("\n")
    
    # Caso 3: Lista con un solo elemento, para verificar min, max y mediana
    print("Prueba 3: Lista con un solo elemento")
    stats([5])  # Min y max deben ser 5, mediana debe ser 5
    print("\n")
    
    # Caso 4: Lista con todos los elementos iguales, para verificar moda
    print("Prueba 4: Lista con todos los elementos iguales")
    stats([7, 7, 7, 7, 7])  # Mode debe ser 7
    print("\n")
    
    # Caso 5: Lista con elementos negativos y positivos
    print("Prueba 5: Lista con elementos negativos y positivos")
    stats([-1, -2, 0, 1, 2])  # Min debe ser -2, max debe ser 2, median debe ser 0
    print("\n")
    
    # Caso 6: Lista con elementos grandes
    print("Prueba 6: Lista con elementos grandes")
    stats([1000, 5000, 10000, 15000, 20000])  # Min, max, median
    print("\n")
    
    # Caso 7: Lista vacía (debe cubrir el caso donde no hay elementos)
    print("Prueba 7: Lista vacía")
    stats([])  # Min, max, median no deben existir
    print("\n")
    
# Ejecutar las pruebas
test()