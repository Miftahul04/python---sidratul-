correct_pin = "1234"
attempts = 3
while attempts > 0:
    pin = input("Enter your 4-digit PIN:")

    if pin == correct_pin:
        print("Welcome to your account")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect PIN. Attempts remaining: {attempts}")
if attempts == 0:
    print("Access denied. Too many incorrect attempts.")