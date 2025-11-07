# ============================================================
# MÉTODO DE ORDENAMIENTO POR SELECCIÓN (Selection Sort)
# ============================================================

def selection_sort(lista):
    n = len(lista)
    
    # Recorremos toda la lista
    for i in range(n - 1):
        # Suponemos que el mínimo está en la posición actual
        indice_minimo = i
        
        # Buscamos el menor elemento en el resto de la lista
        for j in range(i + 1, n):
            if lista[j] < lista[indice_minimo]:
                indice_minimo = j  # Actualizamos si encontramos un valor menor
        
        # Intercambiamos el valor actual con el mínimo encontrado
        lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [64, 25, 12, 22, 11]    # Lista desordenada
    print("Lista original:", datos)
    selection_sort(datos)
    print("Lista ordenada:", datos)
