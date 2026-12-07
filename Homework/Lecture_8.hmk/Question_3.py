n = int(input("Number of items: "))
count = 0
total = 0

while count < n:
    price = int(input("Enter item price: "))
    
    if price == 0:
        print(f"Order cancelled after {count} item(s)")
        break
    
    total += price
    count += 1

else:
    print(f"Total bill: {total}")

print("Next customer please")