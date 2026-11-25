class Memoria:
    #Constructor
    def __init__(self):
        #nombre del jugador
        self.nombre = ""
        #lista de decisiones
        self.decisiones = []
        self.puntuacionVuelo = 0

    #Getter nombre
    def get_nombre(self):
        return self.nombre

    #Setter nombre
    def set_nombre(self, nombre):
        self.nombre = nombre

    #Getter puntuacion
    def get_puntuacion(self):
        return self.puntuacionVuelo
    
    def aumentarPuntuacion(self):
        self.puntuacionVuelo = self.puntuacionVuelo + 1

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