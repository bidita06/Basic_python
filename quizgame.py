questions=("How many elemnts are in the periodic table?:",
           "Which animal lays the largest egg?:",
           "What is the mot abundent gas in earth atmosphere?:",
           "which is the strongest muscle on human body?:",
           "which planet is the hottest in solar system?:")
options=(("A.116 ","B.117 ","C.118 ","D.119 "),
         
         ("A.Whale","B.Crocodile ","C.Elephant ","D.Ostrich "),

         ("A.Nitrogen ","B.Oxygen ","C.Carbon-dioxide ","D.Hydrogen "),

         ("A.Tongue ","B.Cheek ","C.Jaw","D.Heart "),

         ("A.Mercury ","B.Venus ","C.Earth ","D.Mars "))
answers=("C","D","A","c","B")
guesses=[]
score=0
question_num=0
for question in questions:
    print("--------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess=input("enter(A,B,C,D:".upper())
    guesses.append(guess)
    if guess==answers[question_num]:
        score+=1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer")
    question_num +=1
print("---------------------------")
print('       RESULTS          ')
print("----------------------------")
print("answers:",end=" ")
for answer in answers:
    print(answer,end=" ")
print()

print("guesses:",end="")
for guess in guesses:
    print(guess,end=" ")
print()
score=(score/len(questions)*100)
print(f"Your score is:{score}%")