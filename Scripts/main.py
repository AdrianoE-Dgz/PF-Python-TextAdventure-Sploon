# Librerias
import curses
from curses import window, wrapper, flushinp
#from typing import Any
# Importat Clases
from Classes.dialogue_class import Dialogue
from Classes.choice_class import Choice
from dialogue_handler import find_next_dialogue, load_dialogue_file  # pyright: ignore[reportImplicitRelativeImport]
from memory_handler import Memoria

# Variables Globales
attributes: dict[str, int] = {}
continuar: bool = True
current_dial: Dialogue | None = None
#Objeto para guardar la memoria
memoria = Memoria()
#Opciones correctas para los puntos
opcionesPuntos = [ "RINT-5-1", "RINT-6-1", "RINT-7-2", "RINT-8-1", "RINT-9-2", "RINT-M-1", "RINT-A-2", "RINT-R-1", "RINT-10-1", "RINT-11-1", "PAHA-7-1", "PAHA-12-1", "PAHA-18-1", "PAHA-24-2" ]
t_width: int = 0
t_height: int = 0

# -- FUNCIONES DE COMPROBACIÓN Y OBTENCIÓN DE INFORMACIÓN --
def get_terminal_size(stdscr: window) -> None:
    global t_width, t_height
    
    t_height, t_width = stdscr.getmaxyx()

def set_character_attr(stdscr: window) -> None:
    # Aquí es para darle el estilo visual según el personaje que está hablando
    global memoria

    miembroSurimi = memoria.get_robot().strip()
    
    hablador: str = current_dial.name.strip()

    if hablador == "*miembroSurimi*":
        hablador = miembroSurimi
    
    pair_color: int = 0

    match hablador:
        case "Angie":
            pair_color = 4
        case "Megan":
            pair_color = 5
        case "Rayan":
            pair_color = 6
        case "*nombreJugador*":
            pair_color = 7
        case _:
            pair_color = 1

    if hablador.find("nido") != -1 or hablador == "???":
        pair_color = 8
    
    attributes['talking'] = curses.color_pair(pair_color)

def get_speaker(stdscr: window) -> None:
    global memoria, t_width
    
    set_character_attr(stdscr)

    nombre: str = memoria.get_nombre()
    miembroSurimi: str = memoria.get_robot()
     
    left_line: str = "-----"
    right_line: str = "-" * (t_width - len(current_dial.name.replace('*nombreJugador*', nombre)) - 2 - len(left_line))

    stdscr.addstr(0,0,left_line)
    stdscr.addstr(0,len(left_line),f" {current_dial.name.replace('*nombreJugador*', nombre).replace('*miembroSurimi*', miembroSurimi).encode('latin1').decode('utf8')} ", attributes["talking"])
    stdscr.addstr(0,len(left_line) + len(current_dial.name.replace('*nombreJugador*', nombre).replace('*miembroSurimi*', miembroSurimi)) + 2,right_line + '\n')

    stdscr.addstr(2,0,f"{current_dial.text.replace('*nombreJugador*', nombre).replace('*miembroSurimi*', miembroSurimi).encode('latin1').decode('utf8')}\n\n", curses.A_UNDERLINE) # Header Choice

# -- FUNCIONES PARA MOSTRAR DIALOGOS --
def regular_dialogue(stdscr: window) -> str | None:
    global attributes, continuar, current_dial, t_height, t_width
    
    next_dial: str | None = current_dial.next
    
    # Texto de Continuar
    continue_text: str = " Presiona Enter para Continuar "

    if next_dial == "Yes":
        continue_text = " Fin "
    
    init_h: int = t_height - 2
    init_w: int = t_width - len(continue_text)
    
    c = 0  # last character read
    
    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        get_speaker(stdscr)
        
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

    nombre: str = memoria.get_nombre()
    miembroSurimi: str = memoria.get_robot().strip()

    if current_dial is None:
        continuar = False
        exit(1)

    options: list[Choice] = current_dial.choice  # pyright: ignore[reportAssignmentType]
    options = filtrar_opciones_por_puntos(options)
    
    #Si no hay ninguna opcion disponible por puntos
    if not options: 
        continuar = False
        return None

    #opciones disponibles en base a las respuestas anteriores
    disponibles = [ comprobar_opcion(opcion) for opcion in options ]
    # si no hay ninguna opcion disponible
    if not any(disponibles):
        continuar = False
        return None
    
    c: int = 0  # last character read
    opc: int = 0  # current choice

    #Empieza en la primera opcion disponible
    for i in range(len(disponibles)):
        if disponibles[i]:
            opc = i
            break

    # While enter has NOT been pressed (makes a choice)
    #while c != 10:
    while True:
        stdscr.erase() # Empties the Terminal
        get_speaker(stdscr)
        
        # Prints the options
        for i in range(len(options)):
            if not disponibles[i]:
                attr = attributes["disabled"]
            elif i == opc:
                attr = attributes['highlighted']
            else:
                attr = attributes['normal']
            stdscr.addstr("   ", attr)

            #Agrega la etiqueta a las opciones bloqueadas
            #texto = options[i].text
            texto = options[i].text.replace('*nombreJugador*', nombre).replace('*miembroSurimi*', miembroSurimi)
            if not disponibles[i]:
                texto = texto + " [BLOQUEADA]"
            stdscr.addstr(f"{texto.encode('latin1').decode('utf8')}" + '\n', attr)
        c = stdscr.getch()
        flushinp()

        if c == curses.KEY_RESIZE:
            get_terminal_size(stdscr)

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

        if c == 10:
            #Solo permite elegir la opcion si esta disponible
            if disponibles[opc]:
                opcion_seleccionada = options[opc]
                #Añade la decision a la memoria
                memoria.agregar_decision(opcion_seleccionada.id)

                #Si la opcion debe puntuar aumenta la puntuacion
                if opcion_seleccionada.id in opcionesPuntos:
                    memoria.aumentarPuntuacion()

                if current_dial.id.endswith("ROBOT-CHOICE"):
                    memoria.set_robot(opcion_seleccionada.text)

                if current_dial.id == "PAHA-6":
                    memoria.reiniciar_puntuacion()

                return opcion_seleccionada.next
            #Si no se selecciona una disponible, no pasa nada
            continue

# Comprueba que la opcion sea elegible en base a los requisitos y puntos
def comprobar_opcion(opcion: Choice) -> bool:
    if opcion.requirement is not None:
        if not memoria.comprobar_decisiones(opcion.requirement):
            return False

    if opcion.puntuacionMinima is not None:
        if memoria.get_puntuacion() < opcion.puntuacionMinima:
            return False

    return True

# Obtiene las opciones que estan disponibles segun los puntos obtenidos
def filtrar_opciones_por_puntos(opciones: list[Choice]) -> list[Choice]:
    opciones_condicionadas = [opcion for opcion in opciones if opcion.puntuacionMinima is not None]
    if not opciones_condicionadas:
        return opciones

    for opcion in opciones_condicionadas:
        if memoria.get_puntuacion() >= opcion.puntuacionMinima:
            return [opcion]

    #opciones_disponibles = [ opcion for opcion in opciones_condicionadas if memoria.get_puntuacion() >= opcion.puntuacionMinima]
    #if opciones_disponibles:
    #    return opciones_disponibles

    return [opcion for opcion in opciones if opcion.puntuacionMinima is None]

def pantalla_inicio(stdscr: window) -> str:
    curses.curs_set(True)
    stdscr.clear()  
    alto, ancho = stdscr.getmaxyx()
    titulo = "SPOON"
    mensaje = "Introduce tu nombre: "

    stdscr.addnstr(alto // 2 - 2, (ancho - len(titulo)) // 2, titulo, attributes["highlighted"])
    stdscr.addstr(alto // 2 + 2, (ancho - len(mensaje)) // 2, mensaje)
    stdscr.refresh()
    curses.echo()
    valido = False
    while not valido:
        nombre = stdscr.getstr(alto // 2 + 3, (ancho - 30) // 2, 30).decode("utf-8").strip()
        if any(letra.isalpha() for letra in nombre):
            valido = True
        else:
            stdscr.move(alto // 2 + 3, 0)
            stdscr.clrtoeol()
            stdscr.addstr(alto // 2 + 4, (ancho -25) // 2, "Ingresa un nombre valido")
            stdscr.refresh()
            stdscr.move(alto//2 + 3, (ancho - 30) // 2)
    curses.noecho()
    curses.curs_set(False)
    return nombre

# -- FUNCION PRINCIPAL DEL JUEGO --
def main(stdscr: window):
    global attributes, continuar, current_dial, memoria

    #Reiniciar memoria
    memoria = Memoria()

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

    # Apariencia cuando no está disponible
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)
    attributes["disabled"] = ( curses.color_pair(3) )

    # Apariencia por personaje
    curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_YELLOW)
    curses.init_pair(5, curses.COLOR_BLACK, curses.COLOR_BLUE)
    curses.init_pair(6, curses.COLOR_BLACK, curses.COLOR_CYAN)
    curses.init_pair(7, curses.COLOR_BLACK, curses.COLOR_GREEN)
    curses.init_pair(8, curses.COLOR_BLACK, curses.COLOR_RED)

    memoria.set_nombre(pantalla_inicio(stdscr).strip())
    
    # Aquí se ejecuta tal cual el juego
    while continuar:
        current_dial = find_next_dialogue(next_dial)
        
        if current_dial is None or next_dial is None:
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