import random

def number_guessing_game():
    print("================================")
    print("     NUMBER GUESSING GAME")
    print("================================")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter a number between 1 and 100: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.\n")

            elif guess > secret_number:
                print("Too high! Try again.\n")

            else:
                print("\n🎉 Congratulations!")
                print(f"You guessed the correct number: {secret_number}")
                print(f"Total attempts: {attempts}")
                break

        except ValueError:
            print("Please enter a valid number.\n")

number_guessing_game()