marks = [3, 5, 6, "Harry", True, 7, 68, 98, 32]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(marks[-3])
# print(marks[len(marks)-3])
# print(marks[5-3])
# print(marks[2])

if 7 in marks:
    print("Yes")
else:
    print("No")
    
print(marks[1:8])
print(marks[1:8:2])
# This was jumpIndex
lst = [i*i for i in range(10) if i%2==0]
print(lst)