# def average(a, b):
#     print("The average is", (a+b)/2)
# average(6, 4)
# def average(a=9, b=1):
#     print("The average is", (a+b)/2)
# average(1, 3)

def average(*numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    return sum/len(numbers)
c = average(9, 5, 6, 7, 5)
print(c)