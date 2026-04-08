def add8(a0, a1, a2, a3, a4, a5, a6, a7, b0, b1, b2, b3, b4, b5, b6, b7, c0):
    # Inicializar las variables de acarreo
    s1, s2, s3, s4, s5, s6, s7, s8 = False, False, False, False, False, False, False, False
    c1, c2, c3, c4, c5, c6, c7, c8 = False, False, False, False, False, False, False, False

    # Sumar cada bit
    s1 = (a0 != b0) != c0  # Primera suma de bits
    c1 = (a0 and b0) != (c0 and (a0 != b0))  # Calculando el acarreo

    s2 = (a1 != b1) != c1
    c2 = (a1 and b1) != (c1 and (a1 != b1))

    s3 = (a2 != b2) != c2
    c3 = (a2 and b2) != (c2 and (a2 != b2))

    s4 = (a3 != b3) != c3
    c4 = (a3 and b3) != (c3 and (a3 != b3))

    s5 = (a4 != b4) != c4
    c5 = (a4 and b4) != (c4 and (a4 != b4))

    s6 = (a5 != b5) != c5
    c6 = (a5 and b5) != (c5 and (a5 != b5))

    s7 = (a6 != b6) != c6
    c7 = (a6 and b6) != (c6 and (a6 != b6))

    s8 = (a7 != b7) != c7
    c8 = (a7 and b7) != (c7 and (a7 != b7))

    # Retornar los resultados de la suma de los bits
    return (s1, s2, s3, s4, s5, s6, s7, s8, c8)


# Función de prueba
def test_add8():
    # Aquí, puedes probar sumas de 8 bits con valores binarios
    result = add8(1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0)
    print("Resultado de la suma de 8 bits:", result)  # Ejemplo de salida

# Ejecutar la prueba
test_add8()