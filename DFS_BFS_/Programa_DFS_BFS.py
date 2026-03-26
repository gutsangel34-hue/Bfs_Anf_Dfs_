# Autor: Angel Vasquez Sequeda
from collections import deque

# ----------- FUNCION PARA CREAR EL GRAFO -----------
def crear_grafo():
    grafo = {}
    
    n = int(input("Ingrese el número de nodos: "))
    
    for _ in range(n):
        nodo = input("\nNombre del nodo: ")
        vecinos = input(f"Vecinos de {nodo} (separados por espacio): ").split()
        grafo[nodo] = vecinos
    
    return grafo


# ----------- BFS -----------
def bfs(grafo, inicio):
    visitados = set()
    cola = deque([inicio])
    recorrido = []

    while cola:
        nodo = cola.popleft()
        
        if nodo not in visitados:
            visitados.add(nodo)
            recorrido.append(nodo)

            for vecino in grafo[nodo]:
                if vecino not in visitados:
                    cola.append(vecino)

    return recorrido


# ----------- DFS -----------
def dfs(grafo, inicio, visitados=None, recorrido=None):
    if visitados is None:
        visitados = set()
        recorrido = []

    visitados.add(inicio)
    recorrido.append(inicio)

    for vecino in grafo[inicio]:
        if vecino not in visitados:
            dfs(grafo, vecino, visitados, recorrido)

    return recorrido


# ----------- PROGRAMA PRINCIPAL -----------
grafo = crear_grafo()

print("\nGrafo creado:")
for nodo in grafo:
    print(nodo, "->", grafo[nodo])

inicio = input("\nIngrese el nodo inicial: ")

print("\nRecorrido BFS:", bfs(grafo, inicio))
print("Recorrido DFS:", dfs(grafo, inicio))