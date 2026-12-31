import random
def filter_vocabulary(vocabulary, difficulty,topic="Vocabulary"):
    topic_map = {
        "Noun Classes": "noun",
        "Verb Conjugation": "verb",
        "Adjectives": "adjective"
    }
    if topic != "Vocabulary" and topic not in topic_map:
        return []
    
    grammar_type = topic_map.get(topic)
    return [entry for entry in vocabulary if entry["difficulty"] == difficulty 
            and(grammar_type is None 
            or entry["grammar_type"]["type"] == grammar_type)
            ]

def generate_questions(vocabulary, question_count):
    return random.sample(vocabulary, min(question_count, len(vocabulary)))

def generate_mcq(entry, vocabulary):
    correct_answer = entry["translations"][0]

    incorrect_answers = {
        item["translations"][0]
        for item in vocabulary 
        if item["translations"][0] not in entry["translations"]
        }
    
    distractors = random.sample(list(incorrect_answers), min(3, len(incorrect_answers)))
    distractors.append(correct_answer)
    random.shuffle(distractors)
    return {"question": f"What does {entry['word']} mean?","choices": distractors,"correct_answer": correct_answer}

def generate_written(entry):

    accepted_answers = entry["translations"]
    return {"question": f"Translate {entry['word']} into English.","accepted_answers": accepted_answers}

def generate_flashcard(entry):
    
    return {"front":entry['word'],"back":entry['translations'],"example":entry['example']['sentence'], "example_translation":entry['example']['translation']}

def normalize_answer(answer):
    return answer.strip().lower()

def check_written_answer(user_answer, accepted_answers):
    normalized = normalize_answer(user_answer)
    listans = [normalize_answer(ans) for ans in accepted_answers]
    return normalized in listans

def check_mcq_answer(user_answer, correct_answer):
    return normalize_answer(user_answer) == normalize_answer(correct_answer)

def calculate_score(correct, total):
    if total == 0:
        return 0.0
    return round((correct / total) * 100, 2)
    
    