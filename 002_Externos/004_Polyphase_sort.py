# ============================================================
# ORDENAMIENTO EXTERNO: POLYPHASE SORT (versión educativa, corregida)
# ============================================================

from typing import List

def merge_runs(run1: List[int], run2: List[int]) -> List[int]:
    i = j = 0
    out = []
    while i < len(run1) and j < len(run2):
        if run1[i] <= run2[j]:
            out.append(run1[i]); i += 1
        else:
            out.append(run2[j]); j += 1
    out.extend(run1[i:]); out.extend(run2[j:])
    return out

def make_initial_runs(data: List[int], chunk_size: int) -> List[List[int]]:
    runs = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i+chunk_size]
        chunk.sort()
        runs.append(chunk)
    return runs

def distribute_runs_balanced(runs: List[List[int]]):
    # A y B reciben corridas; C queda vacía
    A, B, C = [], [], []
    toggle = True
    for r in runs:
        (A if toggle else B).append(r)
        toggle = not toggle
    return [A, B, C]

def total_runs(tapes) -> int:
    # Número total de corridas en las 3 cintas
    return sum(len(t) for t in tapes)

def polyphase_sort(data: List[int], chunk_size: int = 4) -> List[int]:
    if not data:
        return []

    # 1) Corridas iniciales y distribución balanceada
    runs = make_initial_runs(data, chunk_size)
    tapes = distribute_runs_balanced(runs)  # tapes = [A, B, C], cada una: lista de corridas (listas ordenadas)

    # 2) Pasadas de mezcla hasta que quede UNA sola corrida total
    while total_runs(tapes) > 1:
        # Elegimos cinta destino: si existe una vacía, esa; si no, la de menos corridas
        empty_idxs = [i for i, t in enumerate(tapes) if len(t) == 0]
        if empty_idxs:
            empty_idx = empty_idxs[0]
        else:
            # rarísimo aquí, pero por seguridad
            empty_idx = min(range(3), key=lambda i: len(tapes[i]))

        src_idxs = [i for i in range(3) if i != empty_idx]
        src1, src2 = tapes[src_idxs[0]], tapes[src_idxs[1]]
        target = []

        if len(src1) > 0 and len(src2) > 0:
            # Caso normal: mezclar corridas de a pares, una de cada fuente
            while len(src1) > 0 and len(src2) > 0:
                r1 = src1.pop(0)
                r2 = src2.pop(0)
                target.append(merge_runs(r1, r2))
            # Si sobró algo en alguna fuente, pasan como “corridas solas”
            while len(src1) > 0:
                target.append(src1.pop(0))
            while len(src2) > 0:
                target.append(src2.pop(0))
        else:
            # Solo hay corridas en UNA fuente: fusionar por pares dentro de esa misma fuente
            src = src1 if len(src1) > 0 else src2
            while len(src) > 1:
                r1 = src.pop(0)
                r2 = src.pop(0)
                target.append(merge_runs(r1, r2))
            if len(src) == 1:
                target.append(src.pop(0))

        # Escribimos en destino y dejamos las fuentes como quedaron (posiblemente vacías)
        tapes[empty_idx] = target

    # 3) Resultado: la única corrida que queda
    final_tape = next(t for t in tapes if len(t) > 0)
    # Ahora sí debe quedar exactamente UNA corrida
    assert len(final_tape) == 1, "Debería quedar una sola corrida final."
    return final_tape[0]

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [42, 7, 19, 3, 55, 12, 8, 27, 1, 33, 16, 24, 5, 61, 2]
    print("Lista original:", datos)
    ordenada = polyphase_sort(datos, chunk_size=4)
    print("Lista ordenada:", ordenada)
