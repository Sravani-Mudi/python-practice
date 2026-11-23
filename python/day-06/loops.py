# Loops in Python

# 1. For Loop

for i in range(1, 6):
    print(i)


# 2. For Loop with String

name = "Python"

for character in name:
    print(character)


# 3. For Loop with List

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)


# 4. Range Function

for i in range(5):
    print(i)


for i in range(1, 11):
    print(i)


for i in range(2, 11, 2):
    print(i)


# 5. While Loop

number = 1

while number <= 5:
    print(number)
    number += 1


# 6. While Loop with Decrement

number = 5

while number >= 1:
    print(number)
    number -= 1


# 7. Break Statement

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 8. Continue Statement

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 9. Pass Statement

for i in range(1, 6):
    pass


# 10. Else with For Loop

for i in range(1, 6):
    print(i)
else:
    print("Loop Completed")


# 11. Else with While Loop

number = 1

while number <= 3:
    print(number)
    number += 1
else:
    print("Loop Completed")


# 12. Nested Loop

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 13. Loop through Dictionary

student = {
    "name": "Sravani",
    "age": 20,
    "course": "Python"
}

for key, value in student.items():
    print(key, value)