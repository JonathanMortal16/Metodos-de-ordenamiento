# ============================================================
# EXTERNAL SORTING: DISTRIBUTION OF INITIAL RUNS (Fibonacci)
# ============================================================

from typing import List, Tuple, Dict, Optional

# ----------------------------
# 1) Generar corridas iniciales
# ----------------------------
def make_initial_runs(data: List[int], chunk_size: int) -> List[List[int]]:
    """Parte la lista en trozos de tamaño fijo y ordena cada trozo."""
    runs = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i+chunk_size]
        chunk.sort()
        runs.append(chunk)
    return runs

# -----------------------------------------
# 2) Calcular partición tipo Fibonacci (A,B,C)
# -----------------------------------------
def fibonacci_upto(n: int) -> List[int]:
    """Devuelve la secuencia Fibonacci hasta alcanzar >= n."""
    F = [1, 1]  # Usamos F1=1, F2=1 (convención común en Polyphase)
    while F[-1] < n:
        F.append(F[-1] + F[-2])
    return F

def fibonacci_partition_for_runs(num_runs: int) -> Tuple[int, int, int, int]:
    """
    Dado un número de corridas reales, calcula:
    - total_target: F(k), Fibonacci más cercano >= num_runs
    - a_count, b_count, c_count: distribución inicial (C=0)
    Usaremos el patrón clásico Polyphase: A = F(k-1), B = F(k-2), C = 0
    """
    F = fibonacci_upto(num_runs)
    total_target = F[-1]              # F(k) >= num_runs
    a_count = F[-2] if len(F) >= 2 else 1  # F(k-1)
    b_count = F[-3] if len(F) >= 3 else 1  # F(k-2)
    c_count = 0
    # Confirmación: a_count + b_count == total_target (para inicio con C vacía)
    # (Con nuestra convención F=[1,1,2,3,5,...], se cumple: F(k-1)+F(k-2)=F(k))
    return a_count, b_count, c_count, total_target

# -------------------------------------------------
# 3) Distribuir corridas reales + dummies en A, B, C
# -------------------------------------------------
def distribute_initial_runs_fibonacci(runs: List[List[int]]) -> Dict[str, List[Optional[List[int]]]]:
    """
    Distribuye corridas en A y B siguiendo Fibonacci, dejando C vacía.
    Agrega corridas dummy (None) si faltan para completar el patrón.
    Retorna un dict con 'A','B','C' como listas de corridas (None=dummy).
    """
    num_real = len(runs)
    a_need, b_need, c_need, total_target = fibonacci_partition_for_runs(num_real)
    dummies_needed = total_target - num_real  # cuántas faltan para completar Fibonacci

    # Reparto sencillo: llenar A hasta a_need, luego B hasta b_need.
    A, B, C = [], [], []

    # 1) Llenar A con corridas reales hasta donde alcance
    take_A = min(a_need, len(runs))
    A.extend(runs[:take_A])
    runs = runs[take_A:]

    # 2) Llenar B con corridas reales
    take_B = min(b_need, len(runs))
    B.extend(runs[:take_B])
    runs = runs[take_B:]

    # Si todavía quedan corridas reales (raro), las ponemos en A o B hasta completar
    while len(A) < a_need and runs:
        A.append(runs.pop(0))
    while len(B) < b_need and runs:
        B.append(runs.pop(0))

    # 3) Agregar dummies si faltan para completar la forma Fibonacci
    # Preferencia: agregar primero a A hasta a_need y luego a B hasta b_need.
    while len(A) < a_need and dummies_needed > 0:
        A.append(None)  # dummy
        dummies_needed -= 1
    while len(B) < b_need and dummies_needed > 0:
        B.append(None)  # dummy
        dummies_needed -= 1

    # C debe iniciar vacío
    assert len(A) == a_need and len(B) == b_need and len(C) == c_need
    return {"A": A, "B": B, "C": C}

# ------------------------------------------------------------
# Ejemplo de uso y visualización simple
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [42, 7, 19, 3, 55, 12, 8, 27, 1, 33, 16, 24, 5, 61, 2]
    print("Datos originales:", datos)

    # 1) Generar corridas iniciales de tamaño 4
    runs = make_initial_runs(datos, chunk_size=4)
    print(f"\nCorridas reales generadas ({len(runs)}):")
    for i, r in enumerate(runs, 1):
        print(f"  Run {i:02d}: {r}")

    # 2) Distribuir según Fibonacci (A/B, C vacía)
    tapes = distribute_initial_runs_fibonacci(runs)
    print("\nDistribución inicial (Fibonacci) para Polyphase (C vacía):")
    for name in ["A", "B", "C"]:
        lista = tapes[name]
        print(f"  Cinta {name}  (total = {len(lista)}):")
        for i, r in enumerate(lista, 1):
            if r is None:
                print(f"    [{i:02d}] DUMMY")
            else:
                print(f"    [{i:02d}] {r}")
