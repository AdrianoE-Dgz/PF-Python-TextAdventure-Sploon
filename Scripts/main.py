# Librerias
import curses
from curses import window, wrapper, flushinp
#from typing import Any
# Importat Clases
from Classes.dialogue_class import Dialogue
from Classes.choice_class import Choice
from dialogue_handler import find_next_dialogue, load_dialogue_file
from memory_handler import Memoria

# Variables Globales
attributes: dict[Any, Any] = {}  # pyright: ignore[reportUndefinedVariable]
continuar: bool = True
curren_dial: Dialogue | None = None
#Objeto para guardar la memoria
memoria = Memoria()
#Opciones correctas para los puntos
opcionesPuntos = [ "RINT-5-1", "RINT-6-1", "RINT-7-2", "RINT-8-1", "RINT-9-2", "RINT-M-1", "RINT-A-2", "RINT-R-1", "RINT-10-1", "RINT-11-1" ]

def regular_dialogue(stdscr: window) -> str | None:
    global attributes
    global continuar
    global curren_dial
    
    next_dial = curren_dial.next
    nombre = memoria.get_nombre()
    c = 0  # last character read

    # While enter has NOT been pressed (makes a choice)
    while c != 10:
        stdscr.erase() # Empties the Terminal
        #stdscr.addstr(f"{curren_dial.name}\n")
        #stdscr.addstr(f"{curren_dial.text}\n\n", curses.A_UNDERLINE) # Header Choice
        stdscr.addstr(f"{curren_dial.name.replace('*nombreJugador*', nombre)}\n")
        stdscr.addstr(f"{curren_dial.text.replace('*nombreJugador*', nombre)}\n\n", curses.A_UNDERLINE) # Header Choice
        
        stdscr.addstr("Press Enter to Continue", attributes["highlighted"])
        c = stdscr.getch()
        flushinp()

        # Terminates program when pressed "esc"
        if c == 27:
            continuar = False
            return

    return next_dial
  
def choice_dialogue(stdscr: window) -> str | None:
    global attributes
    global continuar
    global curren_dial
    nombre = memoria.get_nombre()

    if curren_dial is None:
        continuar = False
        exit(1)

    options: list[Choice] = curren_dial.choice  # pyright: ignore[reportAssignmentType]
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
    
    c = 0  # last character read
    opc = 0  # current choice

    #Empieza en la primera opcion disponible
    for i in range(len(disponibles)):
        if disponibles[i]:
            opc = i
            break

    # While enter has NOT been pressed (makes a choice)
    #while c != 10:
    while True:
        stdscr.erase() # Empties the Terminal
        #stdscr.addstr(f"{curren_dial.name}\n")
        #stdscr.addstr(f"{curren_dial.text}\n\n", curses.A_UNDERLINE) # Header Choice
        stdscr.addstr(f"{curren_dial.name.replace('*nombreJugador*', nombre)}\n")
        stdscr.addstr(f"{curren_dial.text.replace('*nombreJugador*', nombre)}\n\n", curses.A_UNDERLINE) # Header Choice
                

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
            texto = options[i].text.replace('*nombreJugador*', nombre)
            if not disponibles[i]:
                texto = texto + " [BLOQUEADA]"
            stdscr.addstr(f"{texto}" + '\n', attr)
        c = stdscr.getch()
        flushinp()

        # Goes up the options
        if c == curses.KEY_UP and opc > 0:
            opc -= 1

        # Goes down the options
        elif c == curses.KEY_DOWN and opc < len(options) - 1:
            opc += 1

        # Terminates program when pressed "esc"
        if c == 27:
            continuar = False
            return

    #next_dial: str = str(options[opc].next)
    #return next_dial
        if c == 10:
            #Solo permite elegir la opcion si esta disponible
            if disponibles[opc]:
                opcion_seleccionada = options[opc]
                #Añade la decision a la memoria
                memoria.agregar_decision(opcion_seleccionada.id)
                #Si la opcion debe puntuar aumenta la puntuacion
                if opcion_seleccionada.id in opcionesPuntos:
                    memoria.aumentarPuntuacion()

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
    global attributes
    global continuar
    global curren_dial
    global memoria

    #Reiniciar memoria
    memoria = Memoria()

    stdscr.clear()
    continuar = True
    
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

    # Apariencia cuando no está disponible
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)
    attributes["disabled"] = ( curses.color_pair(3) )

    memoria.set_nombre(pantalla_inicio(stdscr))
    
    # Aquí se ejecuta tal cual el juego
    while continuar:
        if next_dial is None:
            #Que pasa si no hay opciones posibles
            break;
        
        curren_dial = find_next_dialogue(next_dial)
        
        if curren_dial is None:
            continuar = False
            return
        
        if curren_dial.choice is not None:
            next_dial = choice_dialogue(stdscr)
        elif curren_dial.next is not None:
            next_dial= regular_dialogue(stdscr)

if __name__ == "__main__":
    # -- CARGAR DIALOGOS --
    load_dialogue_file()
    
    wrapper(main)