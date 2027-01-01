a = input("Enter any value between 5 and 9 or ('quit'): ")
if a == 'quit':
    print("Program exited successfully")
elif int(a) <= 5 or int(a) >= 9:
    raise ValueError("Value should be between 5 and 9 or ('quit')")
else:
    print("Invalid syntax")

