import json
def load_vocabulary():
    try:
        with open("data/luganda/vocabulary.json", "r", encoding="utf-8") as file:
            vocabulary = json.load(file)
        return vocabulary
    except FileNotFoundError:
        print("Student file not found.")
        raise
    except json.JSONDecodeError:
        print("Invalid JSON formatting.")
        raise

def save_vocabulary(vocabulary):
    with open("data/luganda/vocabulary.json", "w", encoding="utf-8") as file:
        json.dump(vocabulary, file, indent=4, ensure_ascii=False)

def add_vocabulary(entry):

    
    if not validate_entry(entry):
        return False
    
    load = load_vocabulary()
    for ent in load:
        if ent["id"] == entry["id"]:
            return False
    load.append(entry)

    save_vocabulary(load)
    return True

def validate_entry(entry):
    required = {"id":str,"word":str,"translations":list,"difficulty":str,"category":str,"example":dict,"grammar_type":dict}
    for req, ty in required.items():
        if req not in entry:
            return False
        
        if not isinstance(entry[req], ty):
            return False

        if not entry[req]:
            return False
        
    return True
    
if __name__ == "__main__":
    words = load_vocabulary()
    #print(len(words))
    #print(words[1]["word"])

    #print(add_vocabulary(words[0]))
    #print(len(load_vocabulary()))

    ##for entry in words:
    ##    print(f"{entry['word']}: {', '.join(entry['translations'])}")

    newentry = {
        "id": "LUG005",
        "word": "omuti",
        "translations": ["tree"],
        "difficulty": "Easy",
        "category": "Nature",
        "example": {
            "sentence": "Omuti mubi",
            "translation": "The tree is bad."
        },
        "grammar_type": {
            "type": "noun",
            "forms": {
                "singular": "omuti",
                "plural": "emiti"
            },
            "noun_classes": [3, 4]
        }
    }
    add_vocabulary(load_vocabulary()[0])
    
    print(add_vocabulary(newentry))
    print(len(load_vocabulary()))
    