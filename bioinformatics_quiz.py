# Bioinformatics quiz 
 
questions = ("What does DNA stand for?",
             "What is the shape of a DNA molecule?", 
             "Which base pairs with Adenine in DNA?", 
             "Which molecule carries genetic information in cells?")

options = (("A) Deoxyribonucleic Acid", "B) Ribonucleic Acid", "C) Deoxyribose Nucleic Acid", "D) None of the above"),
           
           ("A) Double helix", "B) Single strand", "C) Triple helix", "D) None of the above"),
           ("A) Thymine", "B) Cytosine", "C) Guanine", "D) Uracil"),
           ("A) DNA", "B) RNA", "C) Protein", "D) Carbohydrate ")) 


answers = ("A", "A", "A", "B")
guesses = []
score = 0
question_number = 0

for question in questions:
    print("...........................")
    
    print(question)
    for option in options[question_number]:
        print(option, flush=True)
        
    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)
    
    if guess == answers[question_number]:
        score += 1
        print("Correct!")
    else:
        print("Wrong!") 
        print(f"The correct answer is: {answers[question_number]}")
    question_number += 1
print("...........................")
print("results")
print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()
print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()
score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")
