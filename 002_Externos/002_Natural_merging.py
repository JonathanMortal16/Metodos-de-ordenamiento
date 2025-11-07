# ============================================================
# MÉTODO DE ORDENAMIENTO EXTERNO: NATURAL MERGING
# ============================================================

def merge(lista_izq, lista_der):
    """ Une dos listas ordenadas en una sola lista ordenada """
    resultado = []
    i = j = 0

    while i < len(lista_izq) and j < len(lista_der):
        if lista_izq[i] <= lista_der[j]:
            resultado.append(lista_izq[i])
            i += 1
        else:
            resultado.append(lista_der[j])
            j += 1

    resultado.extend(lista_izq[i:])
    resultado.extend(lista_der[j:])
    return resultado


def encontrar_corridas(lista):
    """
    Divide la lista en "corridas naturales", es decir,
    sublistas ya ordenadas de forma creciente.
    """
    corridas = []
    corrida_actual = [lista[0]]

    for i in range(1, len(lista)):
        # Si el siguiente número sigue ordenado, se agrega a la corrida actual
        if lista[i] >= lista[i - 1]:
            corrida_actual.append(lista[i])
        else:
            # Si no, inicia una nueva corrida
            corridas.append(corrida_actual)
            corrida_actual = [lista[i]]
    corridas.append(corrida_actual)
    return corridas


def natural_merging(lista):
    """ Ordena una lista mediante el método de mezcla natural """
    while True:
        corridas = encontrar_corridas(lista)

        # Si solo queda una corrida, ya está ordenado
        if len(corridas) == 1:
            return corridas[0]

        # Mezclamos las corridas de dos en dos
        nueva_lista = []
        i = 0
        while i < len(corridas):
            if i + 1 < len(corridas):
                nueva_lista.append(merge(corridas[i], corridas[i + 1]))
            else:
                nueva_lista.append(corridas[i])  # Si queda una sola corrida sin pareja
            i += 2

        # Unimos todas las corridas mezcladas en una sola lista
        lista = [x for corrida in nueva_lista for x in corrida]


# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [15, 27, 39, 10, 42, 9, 14, 50, 60, 2]
    print("Lista original:", datos)
    ordenada = natural_merging(datos)
    print("Lista ordenada:", ordenada)
