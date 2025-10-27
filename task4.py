# Task 4: Parentheses to Control Precedence

a, b, c = 6, 2, 3

print(f"(a + b) * c = {(a + b) * c}   # Adds first, then multiplies")
print(f"a + (b * c) = {a + (b * c)}   # Multiplies first, then adds")

print(f"(a - b) / c = {(a - b) / c}   # Subtracts first, then divides")
print(f"a - (b / c) = {a - (b / c)}   # Divides first, then subtracts from a")
