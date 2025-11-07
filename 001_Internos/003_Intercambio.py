# ============================================================
# MÉTODO DE ORDENAMIENTO POR INTERCAMBIO (Bubble Sort)
# ============================================================

def bubble_sort(lista):
    n = len(lista)
    
    # Recorremos toda la lista
    for i in range(n - 1):
        # En cada pasada, el elemento más grande "burbujea" al final
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                # Intercambiamos los elementos
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [5, 1, 4, 2, 8]     # Lista desordenada
    print("Lista original:", datos)
    bubble_sort(datos)
    print("Lista ordenada:", datos)
