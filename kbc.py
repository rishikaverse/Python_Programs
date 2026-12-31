questions = ["What is the capital of India?", "Who is the Father of the Nation?", "Which planet is known as the Red Planet?"
]

answers = ["Delhi", "Mahatma Gandhi", "Mars"]

prize = [1000, 2000, 3000]

amount = 0

print("WELCOME TO KBC!")

for i in range(3):

    print("\nQuestion:", questions[i])

    user = input("Enter your answer: ")

    if user.lower() == answers[i].lower():
        print("Correct Answer!")
        amount = prize[i]
        print("You won Rs.", amount)

    else:
        print("Wrong Answer!")
        print("Correct answer is:", answers[i])
        break

print("\nGAME OVER!")
print("Your final winning amount is Rs.", amount)
