# Manipulación de terminal
import curses

options = ["The sneaky thief", "The smarty wizard", "The proletariat"]

def choice_dialogue(stdscr):
    attributes = {}

    # Hide cursor
    curses.curs_set(0);

    # When its not chosen
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    attributes['normal'] = curses.color_pair(1)

    # When its selected
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_WHITE)
    attributes['highlighted'] = curses.color_pair(2)

    c = 0  # last character read
    opc = 0  # current choice

    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        stdscr.addstr("What is your class?\n", curses.A_UNDERLINE) # Header Choice
        
        # Prints the options
        for i in range(len(options)):
            if i == opc:
                attr = attributes['highlighted']
            else:
                attr = attributes['normal']
            stdscr.addstr("   ", attr)
            stdscr.addstr(options[i] + '\n', attr)
        c = stdscr.getch()

        # Goes up the options
        if c == curses.KEY_UP and opc > 0:
            opc -= 1

        # Goes down the options
        elif c == curses.KEY_DOWN and opc < len(options) - 1:
            opc += 1

        # Terminates program when pressed "esc"
        if c == 27:
            exit()

    # Print result of choice
    stdscr.addstr("\nYou chose {0}".format(options[opc]))
    stdscr.getch()

# Call function to make the terminal
curses.wrapper(choice_dialogue)