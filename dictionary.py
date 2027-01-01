dic = {
    "Harry": "Human being",
    "Spoon": "Object"
}
print(dic["Harry"])

dic2 = {
    344: "Rishika",
    56: "Lisa",
    678: "Rosie",
    567: "Neha",
}
print(dic2[567])

info = {'name': 'Karan', 'age': 19, 'eligible': True}
print(info)
# print(info['name'])
print(info.get('name'))
# print(info.get('name2'))
print(info.keys())

for key in info.keys():
    print(f"The vale corresponding to the key {key} is {info[key]}")

print(info.values())    

print(info.items())

for key, value in info.items():
    print(f"The vale corresponding to the key {key} is {info[key]}")