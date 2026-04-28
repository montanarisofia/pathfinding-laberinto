from enum import nonmember


def get_test_maze():
    maze =[
    [0,0,0,1,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
    ]
    start = (0,0)
    goal = (4,4)
    return maze, start, goal

def get_neighbors(maze,node):
    rows=len(maze)
    cols=len(maze[0])
    x,y=node
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    neighbors=[]
    for dx,dy in directions:
        nx,ny=x+dx,y+dy
        if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny]==0:
            neighbors.append((nx,ny))
    return neighbors

def reconstruct_path(parent,goal):
    if goal not in parent:
        return None
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return