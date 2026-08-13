attempt = 0
while attempt < 3:
    password = input("Enter your password:")
    if password == "cyber123":
        print("Access granted")
        break
    else:
        print("Access denied")
    attempt += 1
    if attempt == 3:
        print("Account temporarily locked")


