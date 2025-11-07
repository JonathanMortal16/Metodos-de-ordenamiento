# ============================================================
# MÉTODO DE ORDENAMIENTO EXTERNO: BALANCED MULTIWAY MERGING
# ============================================================

import heapq

def k_way_merge(listas):
    """
    Mezcla k listas ordenadas en una sola lista ordenada usando heap.
    'listas' es una lista de listas YA ORDENADAS.
    """
    resultado = []
    heap = []
    # Inicializamos el heap con el primer elemento de cada lista
    # Guardamos (valor, idx_lista, idx_elemento)
    for i, lst in enumerate(listas):
        if lst:  # puede haber listas vacías
            heapq.heappush(heap, (lst[0], i, 0))

    # Extraemos siempre el menor disponible y avanzamos en su lista origen
    while heap:
        valor, i, j = heapq.heappop(heap)
        resultado.append(valor)
        if j + 1 < len(listas[i]):
            siguiente = listas[i][j + 1]
            heapq.heappush(heap, (siguiente, i, j + 1))

    return resultado


def balanced_multiway_merging(datos, k=3, chunk_size=5):
    """
    Ordena 'datos' simulando mezcla balanceada multi-vías.
    - k: número de vías por pasada (cuántas corridas se mezclan a la vez).
    - chunk_size: tamaño de las corridas iniciales (trozos a ordenar).
    """
    if not datos:
        return []

    # 1) Corridas iniciales: partir en trozos y ordenarlos
    corridas = []
    for i in range(0, len(datos), chunk_size):
        trozo = datos[i:i + chunk_size]
        trozo.sort()
        corridas.append(trozo)

    # 2) Pasadas de mezcla: agrupar de k en k y mezclar con k_way_merge
    while len(corridas) > 1:
        nuevas = []
        for i in range(0, len(corridas), k):
            grupo = corridas[i:i + k]         # hasta k corridas
            mezclada = k_way_merge(grupo)     # mezclar esas k corridas
            nuevas.append(mezclada)
        corridas = nuevas

    # 3) Resultado final: una sola corrida
    return corridas[0]


# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [42, 7, 19, 3, 55, 12, 8, 27, 1, 33, 16, 24, 5, 61, 2]
    print("Lista original:", datos)
    ordenada = balanced_multiway_merging(datos, k=3, chunk_size=4)
    print("Lista ordenada:", ordenada)
