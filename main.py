#quiz game
questions = ["Which keyword is used to find length of Dibas?",
             "What data type is this: [1, 2, 3]?",
             "Which keyword is used to define a function in Python?",
             "What is the output of print(2 ** 3)?"]

options = (("A. len","B. length","C. def","D. print"),
           ("A. tuple","B. List","C. dictionary","D. set"),
           ("A. func","B. define","C. def","D. function"),
           ("A. six","B. five","C. nine","D. eight"))
answers  = ("A","B","C","D")
guesses = []
score = 0

for i in range(0,len(questions)):
    print("-----------------------------------")
    print(questions[i])
    for option in options[i]: 
        print(option)
    guess = input("Enter (A, B, C, D): ")
    guesses.append(guess)
    if guess.upper() == answers[i]:
        print("Correct!")
        score +=1
    else:
        print(f"{answers[i]} is the correct answer")
print("Your guesses are:", end=" ")
for your_choice in guesses:
    print(your_choice,end=" ")
print()
print("correct answers are:", end=" ")
for answer in answers:
    print(answer ,end=" ")
print()
percentage = (score/len(questions)) * 100

print(f"your total score is: {score} and it is {percentage}% of total marks")