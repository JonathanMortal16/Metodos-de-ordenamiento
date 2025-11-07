# ============================================================
# MÉTODO DE ORDENAMIENTO POR MEZCLA (Merge Sort)
# ============================================================

def merge_sort(lista):
    # Caso base: listas de 1 elemento ya están ordenadas
    if len(lista) <= 1:
        return lista

    # Dividimos la lista a la mitad
    mitad = len(lista) // 2
    izquierda = lista[:mitad]
    derecha = lista[mitad:]

    # Ordenamos recursivamente cada mitad
    izquierda = merge_sort(izquierda)
    derecha = merge_sort(derecha)

    # Mezclamos las dos mitades ordenadas
    return mezclar(izquierda, derecha)


def mezclar(izquierda, derecha):
    resultado = []
    i = j = 0

    # Mientras haya elementos en ambas listas, tomamos el menor
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] < derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    # Agregamos los elementos restantes (si quedan)
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [38, 27, 43, 3, 9, 82, 10]
    print("Lista original:", datos)
    ordenada = merge_sort(datos)
    print("Lista ordenada:", ordenada)
