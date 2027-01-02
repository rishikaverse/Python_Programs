# Write a python program to translate a message into secret code language. Use the 
# rules below to translate normal English into secret code language.

# Coding:
# if the word contains atleast 3 characters at the starting and the end
# else:
# simply reverse the string

# Decoding:
# If the word contains less than 3 characters, reverse it
# else:
# remove3 random characters from start and end. Now remove the last letter and append
# it to the beginning

# Your program should ask whether you want to code or decode

# import random
# import string

# def coding(message):
#     words = message.split()
#     coded_words = []

#     for word in words:
#         if len(word) < 3:
#             coded_words.append(word[::-1])
#         else:
#             word = word[1:] + word[0]
#             random_start = ''.join(random.choices(string.ascii_letters, k=3))
#             random_end = ''.join(random.choices(string.ascii_letters, k=3))
#             word = random_start + word + random_end
#             coded_words.append(word)

#     return " ".join(coded_words)


# def decoding(message):
#     words = message.split()
#     decoded_words = []

#     for word in words:
#         if len(word) < 3:
#             decoded_words.append(word[::-1])
#         else:
#             word = word[3:-3]
#             word = word[-1] + word[:-1]
#             decoded_words.append(word)

#     return " ".join(decoded_words)


# choice = input("Do you want to code or decode? ")

# message = input("Enter your message: ")

# if choice.lower() == "code":
#     print("Coded message:", coding(message))

# elif choice.lower() == "decode":
#     print("Decoded message:", decoding(message))

# else:
#     print("Invalid choice! Please enter code or decode.")
    
st = input("Enter message: ")
words = st.split(" ")
coding = input("1 for coding and 0 for decoding: ")
coding = True if coding == 1 else False
if coding:
    nwords = []
    for word in words:
        if len(words) >= 3:
            r1 = "dsf"
            r2 = "jkr"
            stnew = r1 + word[1:] + word[0] + r2 
            nwords.append(stnew)  
        else:
            nwords.append(word[::-1]) 
    print(" ".join(nwords))    
else:
    nwords = []
    for word in words:
        if len(words) >= 3:
            stnew = word[3:-3]
            stnew = stnew[-1:] + stnew[:-1]
            nwords.append(stnew)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))