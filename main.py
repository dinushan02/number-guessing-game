import random

def play_game():
    name = input("What is your name: ")
    if not name:
        name = "Player"
    print(f"Hello {name}, let's play the Number Guessing Game!")

    print("\nChoose difficulty:")
    print("1. Easy   (1–50, 5 attempts)")
    print("2. Medium (1–100, 7 attempts)")
    print("3. Hard   (1–200, 10 attempts)")

    while True:
        try:
            choice = int(input("\nChoose difficulty level (1/2/3): "))
            if choice in [1, 2, 3]:
                break
            print("Please choose 1, 2, or 3")
        except ValueError:
            print("Please only enter whole numbers!")

    levels = {
        1: (1, 50, 5, "Easy"),
        2: (1, 100, 7, "Medium"),
        3: (1, 200, 10, "Hard")
    }

    min_value, max_value, max_attempts, diff_level = levels[choice]

    secret_number = random.randint(min_value, max_value)
    attempts = 0

    print(f"\n{diff_level} mode selected!")
    print(f"I am thinking of a number between {min_value} and {max_value}")

    won = False

    while attempts < max_attempts:
        try:
            user_guess = int(input("\nEnter your guess: "))

            if not (min_value <= user_guess <= max_value):
                print(f"Enter a number between {min_value} and {max_value}")
                continue

            attempts += 1

            if user_guess == secret_number:
                won = True
                print(f"\n🎉 Congratulations {name}! You win!")
                attempt_word = "attempt" if attempts == 1 else "attempts"
                print(f"You guessed the number in {attempts} {attempt_word}!")
                break
            elif user_guess < secret_number:
                print("Too low")
            else:
                print("Too high")
        except ValueError:
            print("Please only enter whole number!")

        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"{remaining} attempts left")

    if not won:
        print(f"\nGame over! The number was {secret_number}")


def main():
    print("Welcome to Number Guessing Game")

    while True:
        play_game()

        continue_again = input("\nDo you want to play again (y/n): ").lower()

        if continue_again == "y":
            continue
        elif continue_again == "n":
            print("Okay, see you next time!")
            break
        else:
            print("Please enter 'y' or 'n'")

if __name__ == "__main__":
    main()

