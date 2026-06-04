fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

for letter in "Hellow World":
    print(letter)

print("------------------------------")
# range() generates a sequence of numbers

for x in range(5):
    print(x)

print("------------------------------")

for number in range(2,6):
    print(number)

print("------------------------------")

for number in range(0, 10, 2):
    print(number)

print("------------------------------")

for x in range(3):
    print(x)
else:
    print("Loop is done")

print("------------------------------")

for x in range(10):
    if x == 5:
        continue
    if x == 8:
        break
    print(x)

print("------------------------------")


scores = [85, 92, 67, 78, 95, 88]

passing_scores = 0

for score in scores:
    if score >=70:
        passing_scores +=1
        print(f"{score} passed")
    else:
        print(f"{score} failed")

print (f"There were {passing_scores} passing scores")

if passing_scores >= 5:
    print("Excellent class performance!")