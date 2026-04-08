def stats(lst):
    min = None
    max = None
    freq = {}

    for i in lst:
        if min is None or abs(i) < abs(min):  # Corregido: usamos abs() para manejar los valores negativos
            min = i
        if max is None or abs(i) > abs(max):  # Corregido: usamos abs() para manejar los valores negativos
            max = i
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1
    
    lst_sorted = sorted(lst)
    if len(lst_sorted) % 2 == 0:
        middle = len(lst_sorted) // 2  # Corregido a // para división entera
        median = (lst_sorted[middle] + lst_sorted[middle - 1]) / 2
    else:
        middle = len(lst_sorted) // 2  # Corregido a // para división entera
        median = lst_sorted[middle]

    mode_times = None
    for i in freq.values():
        if mode_times is None or i > mode_times:
            mode_times = i
    
    mode = []
    for (num, count) in freq.items():
        if count == mode_times:
            mode.append(num)
    
    print("list = " + str(lst))
    print("min = " + str(min))
    print("max = " + str(max))
    print("median = " + str(median))
    print("mode(s) = " + str(mode))

l=[31,32,33,34]
stats(l)
l=[31,32,33,33]
stats(l)

l=[-33,-34]
stats(l)
