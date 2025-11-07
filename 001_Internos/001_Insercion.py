# ============================================================
# MÉTODO DE ORDENAMIENTO POR INSERCIÓN (Insertion Sort)
# ============================================================

# Función que ordena una lista de números de forma ascendente
def insertion_sort(lista):
    # Recorremos desde el segundo elemento hasta el final
    for i in range(1, len(lista)):
        actual = lista[i]          # Guardamos el valor actual
        j = i - 1                  # Posición anterior
        
        # Mientras haya elementos mayores al valor actual, se mueven a la derecha
        while j >= 0 and lista[j] > actual:
            lista[j + 1] = lista[j]
            j -= 1
        
        # Insertamos el valor actual en la posición correcta
        lista[j + 1] = actual

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [5, 2, 9, 1, 5, 6]     # Lista desordenada
    print("Lista original:", datos)
    insertion_sort(datos)           # Ordenamos
    print("Lista ordenada:", datos)
