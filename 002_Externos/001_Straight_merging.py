# ============================================================
# MÉTODO DE ORDENAMIENTO EXTERNO: STRAIGHT MERGING
# ============================================================

def merge(lista_izq, lista_der):
    """ Une dos listas ordenadas en una sola lista ordenada """
    resultado = []
    i = j = 0

    # Comparamos los elementos de ambas listas
    while i < len(lista_izq) and j < len(lista_der):
        if lista_izq[i] <= lista_der[j]:
            resultado.append(lista_izq[i])
            i += 1
        else:
            resultado.append(lista_der[j])
            j += 1

    # Agregamos los elementos restantes (si los hay)
    resultado.extend(lista_izq[i:])
    resultado.extend(lista_der[j:])
    return resultado


def straight_merging(lista):
    """ Ordena una lista mediante el método de mezcla directa (Straight Merging) """
    n = len(lista)
    tamaño_sublista = 1  # Empezamos mezclando pares de 1 en 1

    # Mientras el tamaño del grupo sea menor que la longitud total
    while tamaño_sublista < n:
        i = 0
        while i < n:
            # Definimos los límites de las sublistas a mezclar
            medio = i + tamaño_sublista
            fin = min(i + 2 * tamaño_sublista, n)

            # Mezclamos si ambas partes existen
            if medio < fin:
                lista[i:fin] = merge(lista[i:medio], lista[medio:fin])

            i += 2 * tamaño_sublista

        # Doblamos el tamaño de las sublistas para la siguiente pasada
        tamaño_sublista *= 2

    return lista


# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [38, 27, 43, 3, 9, 82, 10]
    print("Lista original:", datos)
    ordenada = straight_merging(datos)
    print("Lista ordenada:", ordenada)
