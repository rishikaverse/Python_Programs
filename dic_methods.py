ep1 = {122: 45, 123: 67, 132: 78, 645: 79}
ep2 = {134: 65, 143: 86}
ep1.update(ep2)
print(ep1)
# ep1.clear()
# print(ep1)
# empt = {}
# print(empt)
ep1.pop(122)
print(ep1)
ep1.popitem()
print(ep1)
# del ep1
# print(ep1)