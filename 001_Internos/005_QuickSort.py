# ============================================================
# MÉTODO DE ORDENAMIENTO RÁPIDO (QuickSort)
# ============================================================

def quicksort(lista):
    # Caso base: si la lista tiene 0 o 1 elemento, ya está ordenada
    if len(lista) <= 1:
        return lista
    
    # Elegimos un pivote (en este caso, el primer elemento)
    pivote = lista[0]
    
    # Dividimos los elementos en tres listas:
    menores = [x for x in lista[1:] if x < pivote]   # Menores al pivote
    iguales = [x for x in lista if x == pivote]      # Iguales al pivote
    mayores = [x for x in lista[1:] if x > pivote]   # Mayores al pivote
    
    # Ordenamos recursivamente y unimos resultados
    return quicksort(menores) + iguales + quicksort(mayores)

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [10, 7, 8, 9, 1, 5]
    print("Lista original:", datos)
    ordenada = quicksort(datos)
    print("Lista ordenada:", ordenada)
