import copy

laberinto_original = [
    ['F', 1, 0, 1, 1, 1, 1, 1, 1],
    [1, -1, 1, 1, 0, -2, 1, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, -1, 1],
    [1, 1, 1, -1, 0, 1, 0, 1, 1],
    [0, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 1, -2, 0, 1, -1, 1, 1, 1],
    [1, 0, 1, 1, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1],
    ['I', 0, 0, 1, -1, 1, 0, 1, 1]
]

FILAS = 9
COLUMNAS = 9
movimientos = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def imprimir_matriz(matriz):
    for fila in matriz:
        print("\t".join([str(val) for val in fila]))
    print("-" * 30)

def es_valido(x, y, visitados, laberinto):
    if x < 0 or x >= FILAS or y < 0 or y >= COLUMNAS:
        return False
    if laberinto[x][y] == 0 or visitados[x][y]:
        return False
    return True

def obtener_valor_celda(val):
    if val == 'I' or val == 'F':
        return 1
    return int(val)

def resolver_laberinto(x, y, vidas, laberinto, visitados, camino):
    if x == 0 and y == 0:
        camino[x][y] = 'X' 
        return True
    
    valor_celda = obtener_valor_celda(laberinto[x][y])
    if valor_celda < 0:
        vidas += valor_celda # Resta vidas (ej. vidas + (-1))
        
    if vidas <= 0:
        return False

    visitados[x][y] = True
    camino[x][y] = 'X' 
    

    print(f"Avanzando a celda ({x}, {y}) | Vidas restantes: {vidas}")
    
    for mov_x, mov_y in movimientos:
        siguiente_x = x + mov_x
        siguiente_y = y + mov_y
        
        if es_valido(siguiente_x, siguiente_y, visitados, laberinto):
            if resolver_laberinto(siguiente_x, siguiente_y, vidas, laberinto, visitados, camino):
                return True
                
    visitados[x][y] = False
    camino[x][y] = '-'
    return False

print("LABERINTO ORIGINAL:")
imprimir_matriz(laberinto_original)

visitados = [[False for _ in range(COLUMNAS)] for _ in range(FILAS)]
camino_final = [['-' for _ in range(COLUMNAS)] for _ in range(FILAS)]

print("INICIANDO RECORRIDO PASO A PASO:")
exito = resolver_laberinto(8, 0, 3, laberinto_original, visitados, camino_final)

print("\nRESULTADO FINAL:")
if exito:
    print("¡Éxito! El ratón encontró la salida.")
    imprimir_matriz(camino_final)
else:
    print("Fracaso. No se encontró un camino viable para salir.")