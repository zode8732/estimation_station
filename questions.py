import json

def get_questions():
    # can be optimized to user input file in the data folder
    with open("data/estimathon.json", "r") as f:
        data = json.load(f)
    return data["questions"]

def randomize_questions(questions):
    import random
    random.shuffle(questions)
    return questions