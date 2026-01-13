from question import questions
import random 

def get_user_answer():
    while True:
        answer = input("Your asnwer (A/B/C/D): ").upper()
        if answer in [ "A" , "B", "C", "D"]:
            return answer
        else:
            print("❌ Invalid input! Please enter A, B ,C or D.")



def start_quiz():
    score = 0
    total_questions = len(questions)
    
    asked_qustions = [] # to track which question were already asked 

    while len(asked_qustions) < total_questions:
        # Pick random question index
        q_index = random.randint(0 , total_questions - 1)
        if q_index in asked_qustions:
            continue # Skip if already asked
        asked_qustions.append(q_index)
        q = questions[q_index]

        print(f"\nQuestion {len(asked_qustions)} of {total_questions}")
        print(q["question"])

        for opt in q["options"]:
            print(opt)
        answer = get_user_answer()
        if answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! correct answer is : {q["answer"]}")
    percentage = (score / total_questions) * 100
    print("\nQuize Finished!")
    print(f"Your Score: {score}/{total_questions}")
    print(f"Percentage: {percentage}%")
    if percentage >= 50:
        print("✅ You pass!")
    else: 
        print("❌ You failed!")

while True:
    print("\n=== Python Quiz Game ===")
    print("1. Start Quiz")
    print("2. Exit")
    choice = input("Enter choice (1/2): ")
    if choice == "1":
        start_quiz()
    elif choice == "2":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice! Enter 1 or 2.")