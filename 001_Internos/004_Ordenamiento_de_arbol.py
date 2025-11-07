# ============================================================
# MÉTODO DE ORDENAMIENTO POR ÁRBOL (Tree Sort)
# ============================================================

# Definimos una clase para representar cada nodo del árbol
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

# ------------------------------------------------------------
# Insertar un valor en el árbol binario de búsqueda (BST)
# ------------------------------------------------------------
def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)
    if valor < raiz.valor:
        raiz.izq = insertar(raiz.izq, valor)
    else:
        raiz.der = insertar(raiz.der, valor)
    return raiz

# ------------------------------------------------------------
# Recorrido in-order (izquierda, raíz, derecha)
# Devuelve los elementos en orden ascendente
# ------------------------------------------------------------
def recorrido_in_order(raiz, resultado):
    if raiz:
        recorrido_in_order(raiz.izq, resultado)
        resultado.append(raiz.valor)
        recorrido_in_order(raiz.der, resultado)

# ------------------------------------------------------------
# Función principal del Tree Sort
# ------------------------------------------------------------
def tree_sort(lista):
    if not lista:
        return []
    
    # Paso 1: construir el árbol
    raiz = None
    for valor in lista:
        raiz = insertar(raiz, valor)
    
    # Paso 2: recorrer el árbol en orden para obtener la lista ordenada
    resultado = []
    recorrido_in_order(raiz, resultado)
    return resultado

# ------------------------------------------------------------
# Ejemplo de uso
# ------------------------------------------------------------
if __name__ == "__main__":
    datos = [5, 3, 7, 1, 4, 6, 8]
    print("Lista original:", datos)
    ordenada = tree_sort(datos)
    print("Lista ordenada:", ordenada)
