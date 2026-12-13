n = int(input())
numbers = []

for _ in range(n):
    numbers.append(int(input()))

print("Last:", numbers[-1])
print("Sum of first three:", sum(numbers[:3]))
print("Even indexes:", numbers[::2])
print(numbers)