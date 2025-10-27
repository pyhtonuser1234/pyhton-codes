# Task 2: Complex Expressions and Precedence

a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))

result1 = a + b * c
print(f"\na + b * c = {result1}   # b * c first, then add a")

result2 = (a + b) * c
print(f"(a + b) * c = {result2}   # a + b first (because parentheses), then multiply by c")

result3 = a * b / c
print(f"a * b / c = {result3}   # a * b first, then divide by c (left-to-right)")

result4 = a + b - c * a / b
print(f"a + b - c * a / b = {result4}   # c * a, then / b, then a + b, then subtract result")
