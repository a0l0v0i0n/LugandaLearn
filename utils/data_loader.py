import json
def load_vocabulary():
    with open("data/luganda/vocabulary.json", "r", encoding="utf-8") as file:
        vocabulary = json.load(file)
    return vocabulary


words = load_vocabulary()
print(len(words))
print(words[1]["word"])
for entry in words:
    print(f"{entry['word']}: {' ,'.join(entry['translations'])}")
    