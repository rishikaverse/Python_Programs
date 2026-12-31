letter = "Hey my name is {} and I am from {}"
name = "Rishika"
place = "Lucknow"
print(letter.format(name, place))
print(f"Hey my name is {name} and I am from {place}")
print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{place}}")
txt = "for only {price:.2f} dollars!"
print(txt.format(price = 49.09999))
