questions = (
    "What is the capital of France?",
    "Which language is used for web development?",
    "What does CPU stand for?",
    "Which planet is known as the Red Planet?",
    "What is the output of 5 ** 2 in Python?"
)

options = (
    ("A. London", "B. Paris", "C. Rome", "D. Madrid"),
    ("A. Python", "B. HTML", "C. CSS", "D. All of them"),
    ("A. Central Processing Unit", "B. Computer Personal Unit", "C. Central Program Utility", "D. Control Processing User"),
    ("A. Earth", "B. Venus", "C. Mars", "D. Jupiter"),
    ("A. 10", "B. 15", "C. 20", "D. 25")
)

answers = ("B", "D", "A", "C", "D")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------------------------")
    print(question)
    for option in options[question_num]:
        print(f"{option}")
    
    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT:(")
        print(f"{answers[question_num]} is the correct answer")
    question_num +=1
    
    
score = score / len(questions) * 100

print(f"Your Score is {int(score)}%")