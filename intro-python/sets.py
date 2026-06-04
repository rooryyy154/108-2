fruits = {"apple", "banana", "cherry"}
print(fruits)

print("banana" in fruits)

fruits.add("orange")
print(fruits)

fruits.update(["kiwi","mango"])
print(fruits)

fruits.remove("kiwi")
print(fruits)

set1 = {1,2,3}
set2 = {3,4,5,6}

print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))

"""
mini challenge
"""

group_a = {"leo", "sam", "art", "fernanda", "adrian"}
group_b = {"nina", "sam", "lyn", "ariana", "jose"}

print(group_a.union(group_b))
print(group_a.intersection(group_b))
print(group_a.difference(group_b))

group_a.add("maya")
group_b.remove("sam")

print(len(group_a.union(group_b)))

if "nina" in group_a and "nina" in group_b:
    print("nina is helping both groups")
else:
    print("nina is only in one group")

print(group_a)
print(group_b)