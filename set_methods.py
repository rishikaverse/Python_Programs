s = {1, 2, 5, 6}
s2 = {3, 6, 7}
# print(s.union(s2))
s.update(s2)
# print(s)

cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.union(cities2)
# cities3 = cities.intersection(cities2)
# cities3 = cities.symmetric_difference(cities2)
cities3 = cities.difference(cities2)
# print(cities3)
# cities.intersection_update(cities2)
# print(cities)
print(cities.isdisjoint(cities2))
print(cities.issuperset(cities2))
cities4 = {"Tokyo", "Madrid"}
print(cities4.issubset(cities))
cities.add("Helsinki")
print(cities)
cities.remove("Berlin")
print(cities)
item = cities.pop()
print(cities)
print(item)
# del cities
# print(cities)
cities.clear()
print(cities)