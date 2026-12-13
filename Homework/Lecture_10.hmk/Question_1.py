balls = int(input("What are the number of balls?"))
runs = []

for _ in range(balls):
    runs.append(int(input("What is the no. of runs? ")))

print("Total runs:", sum(runs))
print("Biggest hit:", max(runs))
print("Runs:", runs)