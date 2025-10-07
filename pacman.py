"""
Pacman Game

Authors:
Brianna Patten & Harivansh Luchmun

Description:
Implenting a simple version of the classic Pacman game using Python's curses library


Date October 2025

"""

import curses
import random

def main(stdscr):

    #Initialize colors
    curses.start_color()      
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK) 
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_BLUE, curses.COLOR_BLACK) 

    maze = [
        list("#################################"),
        list("#......#.......................#"),
        list("#......#.####.####.####.####.#.#"),
        list("#......#.#  #.#  #.#  #.#  #.#.#"),
        list("#......#.####.####.####.####.#.#"),
        list("#..............................#"),
        list("#.###..###..###..###..###..###.#"),
        list("#..............................#"),
        list("#..............................#"),
        list("#..............................#"),
        list("################################")
    ]



    #Initialize the screen
    height = len(maze)
    width = len(maze[0])


    #Initial position of pacman
    pacman_pos = [2, 2]  # y, x
    score = 0
    lives = 3
    game_over = False

    max_y, max_x = stdscr.getmaxyx()
    height = min(len(maze), max_y)
    width = min(len(maze[0]), max_x)
    win = curses.newwin(height, width, 0, 0)
    win.keypad(1)
    win.timeout
    total_dots = sum(row.count('.') for row in maze)
    dots_left = total_dots 

    key = curses.KEY_RIGHT 

    win.keypad(1)
    win.timeout(100)

    #Game Loop
    while not game_over:
        #Initializing the maze
        for j, row in enumerate(maze):
            for i, char in enumerate(row):
                try:
                    #Creates the maze walls
                    if char == '#':
                        win.addch(j, i, curses.ACS_BLOCK, curses.color_pair(3))
                    #Creates the food
                    if char == '.':
                        win.addch(j, i, curses.ACS_BULLET, curses.color_pair(1))
                except curses.error:
                    continue
                

        win.addch(pacman_pos[0], pacman_pos[1], curses.ACS_DIAMOND, curses.color_pair(2))
        win.addstr(0, 2, f'Score: {score} ', curses.color_pair(1))
        win.addstr(0, width - 12, f'Lives: {lives} ', curses.color_pair(1))


        win.refresh()
        
        #Check player movements
        next_key = win.getch()
        if next_key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            key = next_key

        #Moves pacman location
        new_y, new_x = pacman_pos
        if key == curses.KEY_DOWN:
            new_y += 1
        elif key == curses.KEY_UP:
            new_y -= 1
        elif key == curses.KEY_LEFT:
            new_x -= 1
        elif key == curses.KEY_RIGHT:
            new_x += 1

        win.addch(pacman_pos[0], pacman_pos[1], ' ')
        pacman_pos = [new_y, new_x]


        #Check for collisions with walls
        if pacman_pos[0] >= height or pacman_pos[1] >= width or pacman_pos[0] == 0 or pacman_pos[1] < 0 or maze[pacman_pos[0]][pacman_pos[1]] == '#':
            if key == curses.KEY_DOWN:
                pacman_pos[0] -= 1
            elif key == curses.KEY_UP:
                pacman_pos[0] += 1
            elif key == curses.KEY_LEFT:
                pacman_pos[1] += 1
            elif key == curses.KEY_RIGHT:
                pacman_pos[1] -= 1

        #Check for food collection
        if maze[pacman_pos[0]][pacman_pos[1]] == '.':
            score += 10
            dots_left -= 1
            maze[pacman_pos[0]][pacman_pos[1]] = ' '

        #Render pacman
        win.addch(pacman_pos[0], pacman_pos[1], curses.ACS_DIAMOND, curses.color_pair(2))


        #Check if game is over
        if score == total_dots * 10:
            win.clear()
            win.border(0)

            win.addstr(height//2, width//2 - 5, 'YOU WIN!', curses.color_pair(2))
            win.refresh()
            break
        if lives <= 0:
            win.clear()
            win.border(0)
            win.addstr(height//2, width//2 - 5, 'GAME OVER. Press Q to quit', curses.color_pair(2))
            win.refresh()

            break

    next_key = win.getch()
    while next_key != ord('q'):
        next_key = win.getch()

if __name__ == "__main__":
    curses.wrapper(main)