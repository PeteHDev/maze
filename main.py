from window import Window
from point_line import Point, Line

def main():
    win = Window(1600, 900)

    l1 = Line(Point(0,0), Point(900,900))
    l2 = Line(Point(900,0), Point(0, 900))

    win.draw_line(l1)
    win.draw_line(l2)

    win.wait_for_close()

main()