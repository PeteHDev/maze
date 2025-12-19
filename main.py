from maze import Maze, Window

def main():
    w = 1600
    h = 900
    win = Window("Maze generator-solver", w, h)

    cols = (w // 100) - 2
    rows = (h // 100) - 2
    cell_size_x = w // (cols + 2)
    cell_size_y = h // (rows + 2)
    maze = Maze(cell_size_x, cell_size_y, cols, rows, cell_size_x, cell_size_y, win)
    maze.solve()

    win.wait_for_close()

main()