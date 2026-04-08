import math

# Función original isPrime
def isPrime(number):
    if number == 2:
        return True
    if number <= 1 or (number % 2) == 0:
        return False
    for check in range(3, int(math.sqrt(number))): 
        if (number % check) == 0: 
            return False
    return True

# Añadiendo una aserción en test()
def test():
    # Asegurando que el número 1 no sea considerado primo
    assert isPrime(1) == False  # Este caso debería fallar porque 1 no es primo.
    assert isPrime(2) == True
    assert isPrime(3) == True
    assert isPrime(4) == False
    assert isPrime(5) == True
    assert isPrime(20) == False
    assert isPrime(21) == False
    assert isPrime(22) == False
    assert isPrime(23) == True
    assert isPrime(24) == False

# Nueva función isPrime2 que verifica correctamente si un número es primo
def isPrime2(number):
    if number <= 1:  # 1 no es primo
        return False
    if number == 2:  # El número 2 es primo
        return True
    if number % 2 == 0:  # Los números pares mayores que 2 no son primos
        return False
    for check in range(3, int(math.sqrt(number)) + 1, 2):  # Solo comprobar números impares
        if (number % check) == 0:  # Si el número es divisible por cualquier número, no es primo
            return False
    return True
