# Librerias
from _curses import window
import curses

# Importat Clases
from Classes.dialogue_class import Dialogue
from Classes.choice_class import Choice
from dialogue_handler import find_next_dialogue, load_dialogue_file

# Variables Globales
attributes: dict[Any, Any] = {}  # pyright: ignore[reportUndefinedVariable]
continuar: bool = True
curren_dial: Dialogue | None = None

def regular_dialogue(stdscr: window) -> str | None:
    global attributes
    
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
            continuar = False

    # Print result of choice
    stdscr.addstr("\nYou chose {0}".format(options[opc]))
    stdscr.getch()
    
def choice_dialogue(stdscr: window) -> str | None:
    global attributes
    global continuar

    print("Choice Dialogue")

    if curren_dial is None:
        continuar = False
        exit(1)

    options: list[Choice] = curren_dial.choice  # pyright: ignore[reportAssignmentType]

    c = 0  # last character read
    opc = 0  # current choice

    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        stdscr.addstr(f"{curren_dial.text}\n", curses.A_UNDERLINE) # Header Choice
        
        # Prints the options
        for i in range(len(options)):
            if i == opc:
                attr = attributes['highlighted']
            else:
                attr = attributes['normal']
            stdscr.addstr("   ", attr)
            stdscr.addstr(f"{options[i].text}" + '\n', attr)
        c = stdscr.getch()

        # Goes up the options
        if c == curses.KEY_UP and opc > 0:
            opc -= 1

        # Goes down the options
        elif c == curses.KEY_DOWN and opc < len(options) - 1:
            opc += 1

        # Terminates program when pressed "esc"
        if c == 27:
            continuar = False

    next_dial: str = str(options[opc].next)

    return next_dial

# -- FUNCION PRINCIPAL DEL JUEGO --
def main(stdscr: window):
    global attributes
    global continuar

    # -- CARGAR DIALOGOS --
    load_dialogue_file()

    stdscr.erase() # Empties the Terminal
    
    next_dial: str | None = "narrator.start"
    
    # -- PREPARACIÓN DE CURSES PARA APLICACIÓN --
    # Esconde el cursor
    curses.curs_set(False);

    # Apariencia estandar
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    attributes['normal'] = curses.color_pair(1)

    # Apariencia cuando está seleccionado
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_WHITE)
    attributes['highlighted'] = curses.color_pair(2)
    
    # Aquí se ejecuta tal cual el juego
    while continuar:
        curren_dial = find_next_dialogue(next_dial)
        
        # Obtener dialogo siguiente
        if curren_dial == None:
            print("Current Dialogue is None")
            continuar = False
            exit(1)
            
        if curren_dial.choice != None:
            next_dial = choice_dialogue(stdscr)
            
        elif curren_dial.next != None:
            next_dial = regular_dialogue(stdscr)
           
if __name__ == "__main__":
    curses.wrapper(main)

    print("Termina Código")