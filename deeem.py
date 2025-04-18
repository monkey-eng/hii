import json

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["a) Paris", "b) Rome", "c) Madrid", "d) Berlin"],
        "answer": "a"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["a) 3", "b) 4", "c) 5", "d) 2"],
        "answer": "b"
    },
    {
        "question": "Which is the smallest planet?",
        "options": ["a) Earth", "b) Mars", "c) Mercury", "d) Venus"],
        "answer": "c"
    },
    {
        "question": "Who wrote 'Hamlet'?",
        "options": ["a) Dickens", "b) Austen", "c) Shakespeare", "d) Orwell"],
        "answer": "c"
    },
    {
        "question": "Which is a programming language?",
        "options": ["a) Snake", "b) Python", "c) Eagle", "d) Cobra"],
        "answer": "b"
    }
]

score = 0
for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)
    ans = input("Your answer (a/b/c/d): ").lower()
    if ans == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print("❌ Wrong! The correct answer was " + q["answer"] + "\n")

print("Your final score is: " + str(score) + "/" + str(len(questions)))

# Save result
result = {
    "score": score,
    "total": len(questions)
}
with open("quiz_result.json", "w") as f:
    json.dump(result, f)
