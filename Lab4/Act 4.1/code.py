# Función stats con un error manual introducido
def stats_with_error(lst):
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
    
    # Calcular la mediana (introducimos el error aquí)
    lst_sorted = sorted(lst)
    if len(lst_sorted) % 2 == 0:
        middle = len(lst_sorted) // 2
        # ERROR: Calculamos la mediana incorrectamente (tomando el primer valor del centro en lugar de promediar)
        median = lst_sorted[middle - 1]  # Esto es incorrecto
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

# Casos de prueba para detectar el error
def test_with_error():
    # Caso 1: Lista con un número par de elementos (el error se muestra en este caso)
    print("Prueba 1: Lista con un número par de elementos (mediana incorrecta)")
    stats_with_error([1, 2, 3, 4])  # La mediana debería ser (2 + 3) / 2 = 2.5, pero el error tomará 2
    print("\n")
    
    # Otros casos de prueba previos (los que no deben verse afectados por el error):
    print("Prueba 2: Lista con elementos repetidos (frecuencia)")
    stats_with_error([1, 2, 2, 3, 4])  # Mode debe ser 2
    print("\n")
    
    print("Prueba 3: Lista con un solo elemento")
    stats_with_error([5])  # Min y max deben ser 5, mediana debe ser 5
    print("\n")
    
    print("Prueba 4: Lista con todos los elementos iguales")
    stats_with_error([7, 7, 7, 7, 7])  # Mode debe ser 7
    print("\n")
    
    print("Prueba 5: Lista con elementos negativos y positivos")
    stats_with_error([-1, -2, 0, 1, 2])  # Min debe ser -2, max debe ser 2, median debe ser 0
    print("\n")
    
    print("Prueba 6: Lista vacía")
    stats_with_error([])  # Min, max, median no deben existir
    print("\n")

# Ejecutar las pruebas
test_with_error()