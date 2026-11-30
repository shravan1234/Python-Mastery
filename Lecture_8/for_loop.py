start = int(input("Enter the value of Number: "))
end = int(input("Enter your stopping point: "))
Skip = int(input("Enter your skipping point: "))

for num in range(end,start-1,-1):
    if num == Skip: 
        continue 
    print(num)