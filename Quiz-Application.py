questions = [
        {
            "question": "1. How many major mass extinctions have occurred in Earth's History?",
            "options": ["A. 1", "B. 3", "C. 5", "D. 7"],
            "answer": "C"
        },
        {
            "question": "2. Which microscopic organism is the oldest known surviving form of life on Earth?",
            "options": ["A. Amoeba", "B. Tardigrade", "C. Paramecium", "D. Cyanobacteria"],
            "answer": "D"
        },
        {
            "question": "3. What is the largest snake to ever exist(By Weight)?",
            "options": ["A. Titanoboa", "B. Vasuki Indicus", "C. Green Anaconda", "D.Reticulated Python"],
            "answer": "A"
        },
        {
            "question": "4. What is the largest terrestrial animal?",
            "options": ["A. African Elephant", "B. Giraffe", "C. Blue Whale", "D. Anaconda"],
            "answer": "A"
        },
        {
            "question": "5. What is the largest snake to ever exist(By length)?",
            "options": ["A. Titanoboa", "B. Vasuki Indicus", "C. Green Anaconda", "D.Reticulated Python"],
            "answer": "B"
        }
    ]

score = 0
print("---------------------Quiz---------------------\n")
for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)
    guess = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if guess == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        if guess not in'ABCD':
            print("Incorrect! Not an option\n")
        else:
            print(f"Wrong! The correct answer was {q['answer']}.\n")
print(f"Quiz finished! Your final score is {score}/{len(questions)}.")