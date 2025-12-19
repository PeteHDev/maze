import random
import time
from tkinter import Tk, BOTH, Canvas
from enum import Enum

MOVE_SECONDS = 0.05
BUILD_SECONDS = 0.0025

class Point:
    def __init__(self, x_coord=0, y_coord=0):
        self.x = x_coord
        self.y = y_coord

class Line:
    def __init__(self, start=Point(), end=Point()):
        self.start = start
        self.end = end

    def draw(self, canvas, fill_color="black"):
        canvas.create_line(
            self.start.x, self.start.y, self.end.x, self.end.y, fill=fill_color, width=2
        )

class Cell:
    def __init__(self, window=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.__win = window
        self.visited = False

    def draw(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        top_left = Point(self.__x1, self.__y1)
        top_right = Point(self.__x2, self.__y1)
        bottom_left = Point(self.__x1, self.__y2)
        bottom_right = Point(self.__x2, self.__y2)
        if self.__win == None:
            return
        
        left_wall = Line(top_left, bottom_left)
        if self.has_left_wall:
            self.__win.draw_line(left_wall)
        else:
            self.__win.draw_line(left_wall, "black")
        
        right_wall = Line(top_right, bottom_right)
        if self.has_right_wall:
            self.__win.draw_line(right_wall)
        else:
            self.__win.draw_line(right_wall, "black")
        
        top_wall = Line(top_left, top_right)
        if self.has_top_wall:
            self.__win.draw_line(top_wall)
        else:
            self.__win.draw_line(top_wall, "black")

        bottom_wall = Line(bottom_left, bottom_right)
        if self.has_bottom_wall:
            self.__win.draw_line(bottom_wall)
        else:
            self.__win.draw_line(bottom_wall, "black")

    def draw_move(self, to_cell, undo=False):
        color = "aqua"
        if undo:
            color = "red"
        
        x1 = (self.__x1 + self.__x2) / 2
        y1 = (self.__y1 + self.__y2) / 2
        x2 = (to_cell.__x1 + to_cell.__x2) / 2
        y2 = (to_cell.__y1 + to_cell.__y2) / 2
        start = Point(x1, y1)
        end = Point(x2, y2)
        self.__win.draw_line(Line(start, end), fill_color=color)
        self.__animate()
    
    def __animate(self):
        self.__win.redraw()
        time.sleep(MOVE_SECONDS)

class Window:
    def __init__(self, title="Title", width=640, height=480):
        self.width = width
        self.height = height
        self.__root = Tk()
        self.__root.title(title)
        self.__canvas = Canvas(self.__root, width=self.width, height=self.height, bg="black")
        self.__canvas.pack(fill=BOTH, expand=1)
        self.running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self):
        self.running = True
        while(self.running):
            self.redraw()

    def close(self):
        self.running = False

    def draw_line(self, line=Line(), fill_color="white"):
        line.draw(self.__canvas, fill_color)

class Maze:
    def __init__(
            self,
            x1,
            y1,
            num_cols,
            num_rows,
            cell_size_x,
            cell_size_y,
            win=None,
            seed=None
            ):
        self.x1 = x1
        self.y1 = y1
        self.num_cols = num_cols
        self.num_rows = num_rows
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.__cells = []
        if seed:
            random.seed(seed)

        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_visited()

    def __reset_visited(self):
        for col in self.__cells:
            for cell in col:
                if cell.visited:
                    cell.visited = False

    def __create_cells(self):
        self.__cells = [
                [Cell(self.win) for j in range(0, self.num_rows)] for i in range(0, self.num_cols)
            ]
        for i in range(len(self.__cells)):
            for j in range(len(self.__cells[i])):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        if self.win == None:
            return
        x = self.x1 + self.cell_size_x*i
        y = self.y1 + self.cell_size_y*j
        self.__cells[i][j].draw(x, y, x + self.cell_size_x, y + self.cell_size_y)
        self.__animate()

    def __animate(self):
        self.win.redraw()
        time.sleep(BUILD_SECONDS)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)

    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True
        while True:
            adjacent_unvisited = self.__get_adjacent_unvisited(i, j)
            if len(adjacent_unvisited) == 0:
                self.__draw_cell(i, j)
                return
            next = random.choice(adjacent_unvisited)
            self.__break_adjacent_walls(i, j, next)
            self.__break_walls_r(next[0], next[1])
    
    def __get_adjacent_unvisited(self, i, j):
        adjacent_unvisited = []
        if i > 0 and not self.__cells[i - 1][j].visited:
            adjacent_unvisited.append((i - 1, j))
        if i < self.num_cols - 1 and not self.__cells[i + 1][j].visited:
            adjacent_unvisited.append((i + 1, j))
        if j > 0 and not self.__cells[i][j - 1].visited:
            adjacent_unvisited.append((i, j - 1))
        if j < self.num_rows - 1 and not self.__cells[i][j + 1].visited:
            adjacent_unvisited.append((i, j + 1))
        return adjacent_unvisited

    def __break_adjacent_walls(self, i, j, next):
        if next[1] == j - 1:
            self.__cells[i][j].has_top_wall = False
            self.__cells[i][j - 1].has_bottom_wall = False
            return
        if next[1] == j + 1:
            self.__cells[i][j].has_bottom_wall = False
            self.__cells[i][j + 1].has_top_wall = False
            return
        if next[0] == i - 1:
            self.__cells[i][j].has_left_wall = False
            self.__cells[i - 1][j].has_right_wall = False
            return
        if next[0] == i + 1:
            self.__cells[i][j].has_right_wall = False
            self.__cells[i + 1][j].has_left_wall = False
            return
        
    def __solve_r(self, i, j):
        self.__animate()

        # vist the current cell
        self.__cells[i][j].visited = True

        # if we are at the end cell, we are done!
        if i == self.num_cols - 1 and j == self.num_rows - 1:
            return True

        # move left if there is no wall and it hasn't been visited
        if (
            i > 0
            and not self.__cells[i][j].has_left_wall
            and not self.__cells[i - 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            if self.__solve_r(i - 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i - 1][j], True)

        # move right if there is no wall and it hasn't been visited
        if (
            i < self.num_cols - 1
            and not self.__cells[i][j].has_right_wall
            and not self.__cells[i + 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            if self.__solve_r(i + 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i + 1][j], True)

        # move up if there is no wall and it hasn't been visited
        if (
            j > 0
            and not self.__cells[i][j].has_top_wall
            and not self.__cells[i][j - 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            if self.__solve_r(i, j - 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j - 1], True)

        # move down if there is no wall and it hasn't been visited
        if (
            j < self.num_rows - 1
            and not self.__cells[i][j].has_bottom_wall
            and not self.__cells[i][j + 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            if self.__solve_r(i, j + 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j + 1], True)

        # we went the wrong way let the previous cell know by returning False
        return False

    # create the moves for the solution using a depth first search
    def solve(self):
        return self.__solve_r(0, 0)