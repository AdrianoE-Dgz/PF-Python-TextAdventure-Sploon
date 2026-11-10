# Librerias
import curses

# Importat Clases
from Scripts.Classes.dialogue_class import Dialogue
from Scripts.Classes.choice_class import Choice
from Scripts.dialogue_handler import find_next_dialogue, load_dialogue_file

# Variables Globales
attributes = {}
continuar: bool = True
curren_dial: Dialogue | None = None

def regular_dialogue(stdscr) -> str | None:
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
    
def choice_dialogue(stdscr) -> str | None:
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

# -- FUNCION PRINCIPAL DEL JUEGO --
def main(stdscr):
    global attributes
    global continuar
    
    next_dial: str | None = "narrator.start"
    
    # -- PREPARACIÓN DE CURSES PARA APLICACIÓN --
    # Esconde el cursor
    curses.curs_set(0);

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
            continuar = False
            exit()
            
        if curren_dial.choice != None:
            next_dial = choice_dialogue(stdscr)
            
        elif curren_dial.next != None:
            next_dial = regular_dialogue(stdscr)
           
if __name__ == "__main__":
    # -- CARGAR DIALOGOS --
    load_dialogue_file()
    
    # Activa Curses para toda la terminal
    curses.wrapper(main)