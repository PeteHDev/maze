import math
from window import Maze, Window

def main():
    w = 1600
    h = 900
    win = Window("Maze generator-solver", w, h)

    cols = 16
    rows = 9
    cell_size_x = math.floor(w / cols)
    cell_size_y = math.floor(h / rows)
    grid = Maze(1, 1, cols, rows, cell_size_x, cell_size_y, win)

    win.wait_for_close()

main()