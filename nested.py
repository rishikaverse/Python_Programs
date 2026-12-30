n = int(input("Enter a number: "))
if n < 0:
    print("Number is negative")
elif n> 0:
    if n <= 10:
        print("Number is from 1 to 10")
    elif n > 10 and n <= 20:
        print("Number is from 11 to 20")
    else:
        print("Number is greater than 20")
else:
    print("Number is 0")