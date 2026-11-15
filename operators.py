# Arithmetic operators :
a = (10)
b = (5)

print(a + b) # addition
print(a - b) # subtraction
print(a * b) # multiplication
print(a / b) # division
print(a // b) # floor division
print(a % b) # modulus
print(a ** b) # exponentiation

# Comparison operators :
a = (10)
b = (5)

print(a == b) # equality
print(a != b) # inequality
print(a > b) # greater than
print(a < b) # less than
print(a >= b) # greater than or equal to
print(a <= b) # less than or equal to

# Logical operators :
age = (19)
marks = (85)

print(age >= 18 and marks >= 60) # and
print(age >= 18 or marks >= 90) # or
print(not age >= 18) # not

# Assignment operators :
x = (10)
x += (5)
print(x)
x -= (5)
print(x)
x *= (5)
print(x)
x /= (5)
print(x)
x //= (5)
print(x)
x %= (5)
print(x)
x **=(5)
print(x)

# Membership operators :
name = "Prashast"

print("p" in name) # in
print("z" not in name) # not in
print("z" in name) # in

# Indentity operators :
a = [1, 2, 3, 4]
b = a
c = [1, 2, 3, 4]
print(a is b)
print(a is not c)
print(a is c)

# Bitwise operators :
# AND - [&] : result is 1 if both bits are 1 else 0
# OR - [|] : result is 1 if any of the bits is 1 else 0 
# NOT - [~] : result is 1 if bit is 0 else 0
# XOR - [^] : result is 1 if both bits are different else 0 
# LEFT SHIFT - [<<] : shifts bits to the left
# RIGHT SHIFT - [>>] : shifts bits to the right

a  = (5) # (101)
b  = (3) # (011)
print("a =",a)
print("b =",b)
print(a & b) # result is 1 if both bits are 1 else 0

a = (5)
b = (3)
print(a | b ) # result is 1 if any of the bits is 1 else 0

a = (5)
print(~a) # ~n = -(n+1) 

a = (5)
b = (3)
print(a ^ b) # result is 0 when bits are same

a = (5)
print(a << 1) # shifts the bits left by value 1

b =(10)
print(b >> 1) # shift the bits right by value by 1

# Challenge :
# 1. Create a simple calculator that takes two numbers as input and performs basic arithmetic operations.
a = int(input("Enter first number :"))
b = int(input("Enter second number :"))

print(a + b) # addition
print(a - b) # subtraction
print(a * b) # multiplication
print(a / b) # division
print(a // b) # floor division
print(a % b) # modulus
print(a ** b) # exponentiation
print(a > b) # greater than