from window import Window, Cell

def main():
    win = Window(1600, 900)

    c1 = Cell(win)
    c2 = Cell(win)
    c3 = Cell(win)
    c4 = Cell(win)
    c1.draw(2, 2, 100, 100)
    c2.draw(1111,50, 222, 333)
    c3.draw(333, 400, 500, 500)
    c4.draw(777, 500, 898, 898)

    c1.draw_move(c2)
    c2.draw_move(c3, True)
    c3.draw_move(c4)

    win.wait_for_close()

main()