import random

def questions():
    flashcard=[
    ["What is the capital of France?", "Paris"],
    ["What does AI stand for?", "Artificial Intelligence"],
    ["What is the square root of 64?", "8"],
    ["Who wrote 'Romeo and Juliet'?", "Shakespeare"],
    ["What keyword starts a function in Python?", "def"],
    ["What is the largest planet in our solar system?", "Jupiter"],
    ["How many continents are there?", "7"],
    ["What is the chemical symbol for water?", "H2O"],
    ["What is 9 × 8?", "72"],
    ["Which programming language is known for its readability?", "Python"]]
    return flashcard

def load_question(flashcard):
    random.shuffle(flashcard)
    return flashcard
def quiz_card(card):
    score = 0
    for i, (question, answer) in enumerate(card, start=1):
        user_input = input(f"Question {i}: {question}\n> ").strip()

        if user_input.lower() == "exit":
            break
        if user_input.lower() ==answer.lower():
            score+=1
            print("congratulations efiwe")
        else:
            print("you miss it")
    return score,i
def report(score,total):
    i=total
    percentage=score/total*100
    print(f"\nYour score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")
    if percentage == 100:
         print("congratulation you got all right")    
    elif percentage >= 80 :
         print("80 and above,welldone")
    elif percentage >= 50 :
        print("You try small sha")
    else:
         print("too bad,keep trying")
    return score,total
def main():
    flashcard=questions()
    flashcard=load_question(flashcard)
    score,total =quiz_card(flashcard)
    report(score,total)
    
main()