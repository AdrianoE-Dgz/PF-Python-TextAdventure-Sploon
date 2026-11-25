class Choice:
    def __init__(self,id: str, text: str, next: str, requirement: list[str] | None = None, puntuacionMinima: int | None = None):
        self.id: str = id
        self.text:str = text
        self.next: str = next
        self.requirement: list[str] | None = requirement
        self.puntuacionMinima: int | None = puntuacionMinima