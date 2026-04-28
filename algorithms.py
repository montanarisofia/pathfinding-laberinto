from collections import deque
import heapq
from maze import get_neighbors, reconstruct_path

def bfs(maze,start,goal):
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    expanded = 0

    while queue:
        current = queue.popleft()
        expanded += 1
        if current == goal:
            path = reconstruct_path(parent,goal)
            return path, len(path) - 1, expanded

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
    return None,None,expanded

def dfs(maze,start,goal):
    stack = [start]
    visited = {start}
    parent = {start: None}
    expanded = 0
    while stack:
        current = stack.pop()
        expanded += 1

        if current == goal:
            path = reconstruct_path(parent,goal)
            return path,len(path) -1, expanded
        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)
    return None,None,expanded

def heuristic(node,goal):
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])

def a_star(maze,start,goal):
    open_set=[]
    heapq.heappush(open_set,(0,start))
    g_score = {start: 0}
    parent={start: None}
    expanded = 0
    closed_set = set()

    while open_set:
        _, current= heapq.heappop(open_set)

        if current in closed_set:
            continue
        closed_set.add(current)
        expanded += 1
        if current == goal:
            path = reconstruct_path(parent,goal)
            return path, len(path) - 1, expanded
        for neighbor in get_neighbors(maze, current):
            tentative_g = g_score[current] + 1
            if neighbor in closed_set:
                continue
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                parent[neighbor] = current
                f_score = tentative_g + heuristic(neighbor,goal)
                heapq.heappush(open_set,(f_score,neighbor))
    return None,None,expanded

