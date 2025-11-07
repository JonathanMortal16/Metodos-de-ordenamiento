# ============================================================
# MÉTODO DE ORDENAMIENTO RADIX SORT (POR DÍGITOS)
# ============================================================

def counting_sort(lista, exp):
    """
    Ordena los números según el dígito correspondiente a exp (1, 10, 100...).
    Este paso se basa en el método de conteo (Counting Sort).
    """
    n = len(lista)
    salida = [0] * n      # Lista de salida ordenada temporal
    conteo = [0] * 10     # Contadores para los dígitos (0-9)

    # Contamos cuántas veces aparece cada dígito
    for num in lista:
        indice = (num // exp) % 10
        conteo[indice] += 1

    # Convertimos el conteo en posiciones acumuladas
    for i in range(1, 10):
        conteo[i] += conteo[i - 1]

    # Construimos la lista ordenada según el dígito actual (de derecha a izquierda)
    i = n - 1
    while i >= 0:
        indice = (lista[i] // exp) % 10
        salida[conteo[indice] - 1] = lista[i]
        conteo[indice] -= 1
        i -= 1

    # Copiamos los valores ordenados de vuelta a la lista original
    for i in range(n):
        lista[i] = salida[i]


def radix_sort(lista):
    """
    Ordena una lista de números enteros no negativos utilizando Radix Sort.
    """
    # Encontramos el número más grande para saber cuántos dígitos tiene
    maximo = max(lista)

    # Aplicamos Counting Sort por cada dígito (unidades, decenas, centenas, ...)
    exp = 1
    while maximo // exp > 0:
        counting_sort(lista, exp)
        exp *= 10


# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Lista original:", datos)
    radix_sort(datos)
    print("Lista ordenada:", datos)
