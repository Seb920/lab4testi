import math

def isPrime(number):
    if number <= 1 or (number % 2) == 0:
        return False
    for check in range(3, int(math.sqrt(number)) + 1):  # Corregido: añadimos 1 a la raíz cuadrada
        if number % check == 0:
            return False
    return True

def check(n):
    print("isPrime(" + str(n) + ") = " + str(isPrime(n)))

check(6)
check(7)
check(8)
check(9)
check(25)
check(27)
check(28)
check(29)