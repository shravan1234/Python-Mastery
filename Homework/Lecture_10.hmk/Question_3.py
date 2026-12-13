scores = [int(input("First score: ")), int(input("Second score: ")), int(input("Third score: "))]

index = int(input("What is the index of the score to correct? "))
new_score = int(input("What is the new (correct) score? "))

scores[index] = new_score

print("Updated scores:", scores)
print("Total:", sum(scores))
