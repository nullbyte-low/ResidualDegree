import math

n = 5
length = 7

seq = [k**n for k in range(1, length + 1)]

pyramid = [seq]
while len(pyramid[-1]) > 1:
    last = pyramid[-1]
    next_level = [last[i+1] - last[i] for i in range(len(last)-1)]
    pyramid.append(next_level)

print(f"Pyramid for x^{n}:\n")
for i, level in enumerate(pyramid):
    print(f"Δ^{i}: {level}")

residual = pyramid[-1][0]
factorial = math.factorial(n)

print(f"\nResidual (top of pyramid): {residual}")
print(f"Factorial of degree: {factorial}")
print(f"Match confirmed: {residual == factorial}")
