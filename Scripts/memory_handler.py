class Memoria:
    #Constructor
    def __init__(self):
        #nombre del jugador
        self.nombre: str = ""
        self.robot: str = ""
        #lista de decisiones
        self.decisiones = []
        self.puntuacionVuelo: int = 0

    #Getter nombre
    def get_nombre(self):
        return self.nombre

    #Setter nombre
    def set_nombre(self, nombre: str):
        self.nombre = nombre

    # Getter robot
    def get_robot(self) -> str:
        return self.robot

    # Setter robot
    def set_robot(self, nombre: str):
        self.robot = nombre
    
    #Getter puntuacion
    def get_puntuacion(self):
        return self.puntuacionVuelo
    
    def aumentarPuntuacion(self):
        self.puntuacionVuelo = self.puntuacionVuelo + 1

    def reiniciar_puntuacion(self):
        self.puntuacionVuelo = 0

    #Getter lista de decisiones
    def get_decisiones(self):
        return self.decisiones

    #Funcion para añadir una nueva decision a la lista
    def agregar_decision(self, decision):
        self.decisiones.append(decision)

    #Funcion para buscar si se realizo una decision (Si esta en la lista)
    def buscar_decision(self, decision):
        return decision in self.decisiones

    def comprobar_decisiones(self, requisitos):
        return all(self.buscar_decision(decision) for decision in requisitos )