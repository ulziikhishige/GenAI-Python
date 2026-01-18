import curses
import time

def main(stdscr):
    curses.curs_set(0)
    x, y = 10, 10

    while True:
        stdscr.clear()
        stdscr.addstr(y, x, "@")
        stdscr.refresh()

        key = stdscr.getch()
        if key == ord('q'):
            break
        elif key == curses.KEY_UP:
            y -= 1
        elif key == curses.KEY_DOWN:
            y += 1
        elif key == curses.KEY_LEFT:
            x -= 1
        elif key == curses.KEY_RIGHT:
            x += 1

        time.sleep(0.05)

curses.wrapper(main)
