from window import Window, Cell

def main():
    win = Window(1600, 900)

    c1 = Cell(win)
    c2 = Cell(win)
    c3 = Cell(win)
    c4 = Cell(win)
    c1.draw(2, 2, 100, 100)
    c2.draw(100,100, 222, 333)
    c3.draw(222, 333, 500, 500)
    c4.draw(500, 500, 898, 898)

    win.wait_for_close()

main()