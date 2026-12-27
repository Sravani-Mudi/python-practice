# Operators in Python

# 1. Arithmetic Operators

a = 20
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# 2. Comparison Operators

x = 10
y = 20

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


# 3. Assignment Operators

number = 10

number += 5
print(number)

number -= 2
print(number)

number *= 2
print(number)

number /= 2
print(number)

number //= 2
print(number)

number %= 3
print(number)

number **= 2
print(number)


# 4. Logical Operators

a = 10
b = 20

print(a < b and b > 15)
print(a > b or b > 15)
print(not(a < b))


# 5. Bitwise Operators

a = 10
b = 5

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)


# 6. Membership Operators

fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)
print("Orange" in fruits)
print("Banana" not in fruits)


# 7. Identity Operators

x = [10, 20, 30]
y = x
z = [10, 20, 30]

print(x is y)
print(x is z)
print(x is not z)
