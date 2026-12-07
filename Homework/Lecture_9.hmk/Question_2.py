target = int(input("Enter your savings target: "))

total = 0
days = 0

while total < target:
    savings = int(input("Enter today's savings: "))
    total += savings
    days += 1
    print(f"Day {days} toatl: {total}")
print(f"Target reached in {days} day(s)")