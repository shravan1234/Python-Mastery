items = ["burger", "coke", "fries", "shake", "pizza", "tea"]
print("Food: ")
for i,food in enumerate(items):
    if i % 2 == 0:
        print(food)

print("Drinks: ")
for i,drinks in enumerate(items):
    if i % 2 == 1:
        print(drinks)