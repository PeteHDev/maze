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
