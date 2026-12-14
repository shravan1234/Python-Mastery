names = ["burger", "fries", "pizza", "nachos"]
drinks = ["coke", "shake","lemonade", "sprite"]
prices =[10,12,13,14]
ratings = [4.2, 4.1, 3.8, 4.9]

for name, drink, price, rating in zip(names, drinks, prices, ratings):
    print("="*20)
    print(f"Name: {name}")
    print(f"Drink: {drink}")
    print(f"Price: £{price}")
    print(f"Rating: {rating} stars")