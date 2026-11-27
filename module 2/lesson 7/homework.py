secret = 7
attempts = 3
won = False
while attempts > 0:
    guess_input = input(f"Enter your guess ({attempts} attempts left):")

    if not guess_input.isdigit():
        print("Invalid input! Please enter a number.")
        continue

    guess = int(guess_input)

    if guess == secret:
        print("Correct! You cracked the secret codeand won!")
        won = True
        break
    elif guess < secret:
        print("Too low!")
        pass
    else:
        print("Too high!")
        pass

    attempts -= 1

if not won:
    print(f"Out of attempts! The secret code was {secret}")