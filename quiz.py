import random
import json
from inputimeout import inputimeout, TimeoutOccurred

with open("questions.json", "r") as file:
    questions = json.load(file)

random.shuffle(questions)

score = 0
TIME_LIMIT = 10  # seconds per question

for q in questions:
    print(f"\n[You have {TIME_LIMIT} seconds to answer]")
    try:
        user_input = inputimeout(prompt=q["question"] + " ", timeout=TIME_LIMIT)
    except TimeoutOccurred:
        user_input = ""
        print("Time's up!")

    if user_input.strip().lower() == q["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is " + q["answer"])

print("\nYou scored " + str(score) + " out of " + str(len(questions)))