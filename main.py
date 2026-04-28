from maze import get_test_maze
from algorithms import bfs, dfs, a_star

def show_result(name, result):
    path, length, expanded = result
    print(f"\n{name}")
    print("-"*30)
    print("Camino:", path)
    print("Longitud:", length)
    print("Nodos expandidos:", expanded)

def main():
    maze, start, goal = get_test_maze()
    bfs_result = bfs(maze, start, goal)
    dfs_result = dfs(maze, start, goal)
    a_star_result = a_star(maze, start, goal)
    show_result("BFS", bfs_result)
    show_result("DFS", dfs_result)
    show_result("A*", a_star_result)
if __name__ == "__main__":
    main()