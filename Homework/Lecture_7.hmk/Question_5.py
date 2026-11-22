counter = 0
correct_password = "pizza"

while True:
    attempt = input()
    if attempt == correct_password:
        print("Access granted")
        break
    else:
        counter += 1
        print("Wrong password.")
        if counter == 3:
            print("Locked out")
            break


