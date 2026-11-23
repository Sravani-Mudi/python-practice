# Conditional Statements

# 1. If Statement

age = 20

if age >= 18:
    print("Eligible to vote")

# 2. If-Else Statement

number = 15

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. If-Elif-Else Statement

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# 4. Nested If Statement

age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Entry Allowed")
    else:
        print("ID Required")
else:
    print("Entry Not Allowed")


# 5. Short-Hand If

a = 10
b = 20

if a < b: print("b is greater")


# 6. Short-Hand If-Else

number = 10

print("Even") if number % 2 == 0 else print("Odd")


# 7. Conditional Expression

age = 20

result = "Adult" if age >= 18 else "Minor"

print(result)
