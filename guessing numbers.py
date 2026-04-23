import random

def play_round():
    number = random.randint(1, 100)
    attempts = 0
    print("\nGuess a number between 1 and 100 (type 'q' to quit).")

    while True:
        try:
            raw = input("Enter your guess: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return

        if raw.lower() in ("q", "quit", "exit"):
            print("You quit the game.")
            return

        if not raw.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(raw)
        if not 1 <= guess <= 100:
            print("Please guess a number between 1 and 100.")
            continue

        attempts += 1
        if guess < number:
            print("Too low ⬇")
        elif guess > number:
            print("Too high ⬆")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            return

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    while True:
        play_round()
        try:
            again = input("\nPlay again? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    number_guessing_game()
