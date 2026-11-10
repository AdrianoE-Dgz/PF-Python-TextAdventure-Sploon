from Scripts.Classes.choice_class import Choice

class Dialogue:
    def __init__(self,id,name,text,choice,next):  # pyright: ignore[reportUnknownParameterType, reportMissingParameterType]
        self.id = id
        self.name = name
        self.text = text
        self.choice: Choice | None = choice
        self.next = next
        
    @override
    def __str__(self):
        return f"{self.id} - {self.name} - {self.text} - {self.choice} - {self.next}"