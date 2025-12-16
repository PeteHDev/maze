from tkinter import Tk, BOTH, Canvas
from point_line import Line

class Window:
    def __init__(self, width=640, height=480):
        self.width = width
        self.height = height
        self.__root = Tk()
        self.__canvas = Canvas(self.__root, width=self.width, height=self.height)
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

    def draw_line(self, line=Line(), fill_color="black"):
        line.draw(self.__canvas, fill_color)
