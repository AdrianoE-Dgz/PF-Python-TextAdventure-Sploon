import json
from pathlib import Path

# Importat Clases
from Classes.dialogue_class import Dialogue
from Classes.choice_class import Choice

# Archivo donde se encuentran todos los dialogos
dialogueList: list[Dialogue] = []

def load_dialogue_file():
    global dialogueList

    # Obtiene la carpeta raíz del proyecto
    root: Path = Path(Path(__file__).parent).parent
    print(root)
    
    with open(f"{root}\\Data\\dialogue.json", "r", encoding="latin1") as file:
        data: list[dict[str,str]] = json.load(file)
    
    for text in data:
        matcher: str = "choice"
        
        if "next" in text:
            matcher = "next"
        
        match matcher:
            case "choice":
                vecChoices: list[Choice] = []
                
                # Transformar el vector Choice a otra cosa
                for choice in text["choice"]:
                    vecChoices.append(Choice(choice["id"], choice["dialogue"],choice["next"],choice.get("requirement"),int(choice["puntuacionMinima"]) if "puntuacionMinima" in choice else None))  # pyright: ignore[reportArgumentType]
                
                # Agregar los datos al archivo de dialogueList
                dialogueList.append(Dialogue(text["id"], text["name"], text["dialogue"], vecChoices, None))
        
            case "next": 
                dialogueList.append(Dialogue(text["id"], text["name"], text["dialogue"], None, text["next"]))

def find_next_dialogue(next: str | None) -> Dialogue | None:
    global dialogueList
    
    for text in dialogueList:
        if text.id == next:
            return text

    return None