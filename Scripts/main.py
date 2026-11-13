# Librerias
import curses
from curses import window, wrapper, flushinp

# Importat Clases
from Classes.dialogue_class import Dialogue
from Classes.choice_class import Choice
from dialogue_handler import find_next_dialogue, load_dialogue_file  # pyright: ignore[reportImplicitRelativeImport]

# Variables Globales
attributes: dict[str, int] = {}
continuar: bool = True
current_dial: Dialogue | None = None
t_width: int = 0
t_height: int = 0

# -- FUNCIONES DE COMPROBACIÓN Y OBTENCIÓN DE INFORMACIÓN --
def get_terminal_size(stdscr: window) -> None:
    global t_width, t_height
    
    t_height, t_width = stdscr.getmaxyx()

def set_character_attr(stdscr: window) -> None:
    # Aquí es para darle el estilo visual según el personaje qye está hablando
    pass

# -- FUNCIONES PARA MOSTRAR DIALOGOS --
def regular_dialogue(stdscr: window) -> str | None:
    global attributes, continuar, current_dial, t_height, t_width
    
    next_dial: str | None = current_dial.next
    
    # Texto de Continuar
    continue_text: str = "Presiona Enter para Continuar"
    init_h: int = t_height - 2
    init_w: int = t_width - len(continue_text)
    
    c = 0  # last character read

    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        stdscr.addstr(f"{current_dial.name}\n")
        stdscr.addstr(f"{current_dial.text}\n\n", curses.A_UNDERLINE) # Header Choice
        
        stdscr.addstr(init_h,init_w,continue_text, attributes["highlighted"])
        c = stdscr.getch()
        flushinp()
        
        if c == curses.KEY_RESIZE:
            get_terminal_size(stdscr)
            
            init_h= t_height - 2
            init_w= t_width - len(continue_text)

        # Terminates program when pressed "esc"
        if c == 27:
            continuar = False
            return

    return next_dial
    
def choice_dialogue(stdscr: window) -> str | None:
    global attributes, continuar, current_dial

    if current_dial is None:
        continuar = False
        exit(1)

    options: list[Choice] = current_dial.choice  # pyright: ignore[reportAssignmentType]

    c: int = 0  # last character read
    opc: int = 0  # current choice

    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        stdscr.addstr(f"{current_dial.name}\n")
        stdscr.addstr(f"{current_dial.text}\n\n", curses.A_UNDERLINE) # Header Choice
        
        # Prints the options
        for i in range(len(options)):
            if i == opc:
                attr = attributes['highlighted']
            else:
                attr = attributes['normal']
            stdscr.addstr("   ", attr)
            stdscr.addstr(f"{options[i].text}" + '\n', attr)
        c = stdscr.getch()
        flushinp()

        # Goes up the options
        if c == curses.KEY_UP and opc > 0:
            opc -= 1

        # Goes down the options
        elif c == curses.KEY_DOWN and opc < len(options) - 1:
            opc += 1
            
        if c == curses.KEY_RESIZE:
            get_terminal_size(stdscr)

        # Terminates program when pressed "esc"
        if c == 27:
            continuar = False
            return

    next_dial: str = str(options[opc].next)

    return next_dial

# -- FUNCION PRINCIPAL DEL JUEGO --
def main(stdscr: window):
    global attributes, continuar, current_dial

    get_terminal_size(stdscr)
    stdscr.clear()
    continuar = True
    
    next_dial: str | None = "narrator.start"
    
    # -- PREPARACIÓN DE CURSES PARA APLICACIÓN --
    # Esconde el cursor
    _ = curses.curs_set(False);

    # Apariencia estandar
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    attributes['normal'] = curses.color_pair(1)

    # Apariencia cuando está seleccionado
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_WHITE)
    attributes['highlighted'] = curses.color_pair(2)
    
    # Aquí se ejecuta tal cual el juego
    while continuar:
        current_dial = find_next_dialogue(next_dial)
        
        if current_dial is None:
            continuar = False
            return
        
        if current_dial.choice is not None:
            next_dial = choice_dialogue(stdscr)
            
        elif current_dial.next is not None:
            next_dial= regular_dialogue(stdscr)

if __name__ == "__main__":
    # -- CARGAR DIALOGOS --
    load_dialogue_file()
    
    # -- EJECUTAR CURSES TERMINAL --
    wrapper(main)