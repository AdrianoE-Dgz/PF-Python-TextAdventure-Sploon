# from typing import override

from Classes.choice_class import Choice

class Dialogue:
    def __init__(self,id,name,text,choice,next):  # pyright: ignore[reportUnknownParameterType, reportMissingParameterType]
        self.id: str = id
        self.name: str = name
        self.text: str = text
        self.choice: list[Choice] | None = choice
        self.next: str | None = next
        
    # @override
    def __str__(self):
        return f"{self.id} - {self.name} - {self.text} - {self.choice} - {self.next}"