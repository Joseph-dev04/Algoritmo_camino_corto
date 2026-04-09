import heapq
#Algoritmo para encontrar el camino mas corto
#Principal siempre debemos saber el punto de inicio y fin
#Luego en base a la heuristica o sesgo que tenemos al buscar las casillas del camino
#en este caso sera la formula manhattan

def heuristic(a, b):
    #Formula de la distancia Manhattan
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(maze, start, goal):
    #Filas y columnas
    rows = len(maze)
    cols = len(maze[0])

    #Necesitamos una lista que almacenara las casillas que todavia podemos explorar
    open_set = []
    #Mediante los metodos de un monticulo o cola, asignaremos a open_set como inicio el start
    #start seria la casilla de inicio del jugador en este caso
    heapq.heappush(open_set, (0, start))

    #Guarda el camino recorrido
    #en caso de no poder avanzar, simplemente retrocedemos
    came_from = {}

    #Explicacion de como seleccionar la casilla mas adecuada
    #siempre seguiremos lo siguiente f(x) = g(x) + h(x)
    g_score = {start:0}
    f_score = {start: heuristic(start,goal)}

    #Necesitamos un bucle infinito para los calculos constantes
    while open_set:
        #iremos guardando la posicion en la que nos encontramos
        current = heapq.heappop(open_set)[1]
        #si la celdas es igual a la de destino
        if current == goal:
            #entonces reconstruimos el camino
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            #revertimos por que el camino correcto es al revez
            path.reverse()
            return path
        #en caso de no ser la meta procedemos con los vecinos, no sin antes guardar las coordenadas
        x, y = current
        neighbors = [
            (x+1,y), (x-1, y),
            (x, y+1), (x, y-1)
        ]
        for nx, ny in neighbors:
            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 1:
                    continue

                tentive_g = g_score[current] + 1

                if (nx, ny) not in g_score or tentive_g < g_score[(nx, ny)]:
                    came_from[(nx, ny)] = current
                    g_score[(nx, ny)] = tentive_g
                    f_score[(nx, ny)] = tentive_g + heuristic((nx, ny), goal)

                    heapq.heappush(open_set, (f_score[(nx, ny)], (nx, ny)))
    #No hay camino
    return None