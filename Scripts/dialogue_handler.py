import json
from pathlib import Path
from typing import final, override

class Dialogue:
    def __init__(self,id,name,text,choice,next):  # pyright: ignore[reportUnknownParameterType, reportMissingParameterType]
        self.id = id
        self.name = name
        self.text = text
        self.choice = choice
        self.next = next
        
    @override
    def __str__(self):
        return f"{self.id} - {self.name} - {self.text} - {self.choice} - {self.next}"
    
class Choice:
    def __init__(self,text,next):
        self.text = text
        self.next = next

jsonFile: list[Dialogue] = []

def load_dialogue_file():
    global jsonFile

    # Obtiene la carpeta raíz del proyecto
    root: Path = Path(Path(__file__).parent).parent
    print(root)
    
    with open(f"{root}\\Data\\dialogue.json", "r") as file:
        data: list[dict[str,str]] = json.load(file)
    
    for text in data:
        if "choice" in text:
            vecChoices: list[Choice] = []
            
            # Transformar el vector Choice a otra cosa
            for choice  in text["choice"]:
                vecChoices.append(Choice(choice["dialogue"],choice["next"]))  # pyright: ignore[reportArgumentType]
            
            # Agregar los datos al archivo de jsonFile
            jsonFile.append(Dialogue(text["id"], text["name"], text["dialogue"], vecChoices, None))   # pyright: ignore[reportUnknownMemberType]
        
        elif "next" in text: 
            jsonFile.append(Dialogue(text["id"], text["name"], text["dialogue"], None, text["next"]))
            
    for variable in jsonFile:
        print(variable)

def find_next_dialogue(next: str):
    global jsonFile
    
    for text in jsonFile:
        if text.id == next:
            return text

    return None
    

if __name__ == "__main__":
    load_dialogue_file()