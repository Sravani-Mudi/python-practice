#Problems on Conditional Statements

# 1. Check Positive or Negative Number

number = 25

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 2. Check Even or Odd Number

number = 16

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. Find Largest of Two Numbers

a = 25
b = 40

if a > b:
    print("A is Largest")
elif b > a:
    print("B is Largest")
else:
    print("Both are Equal")


# 4. Find Largest of Three Numbers

a = 10
b = 30
c = 20

if a >= b and a >= c:
    print("A is Largest")
elif b >= a and b >= c:
    print("B is Largest")
else:
    print("C is Largest")


# 5. Check Leap Year

year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 6. Check Divisibility by 5 and 11

number = 55

if number % 5 == 0 and number % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not Divisible")


# 7. Check Vowel or Consonant

character = "a"

if character.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")


# 8. Calculate Grade

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 50:
    print("Grade D")
else:
    print("Fail")


# 9. Check Eligibility for Voting

age = 20

if age >= 18:
    print("Eligible for Voting")
else:
    print("Not Eligible for Voting")


# 10. Check Character Type

character = "7"

if character.isalpha():
    print("Alphabet")
elif character.isdigit():
    print("Digit")
else:
    print("Special Character")