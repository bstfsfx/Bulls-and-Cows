import random
import itertools

def generate_secret_number():
    """Generate a random 4-digit number with unique digits."""
    digits = random.sample('0123456789', 4)
    return ''.join(digits)

def calculate_feedback(secret, guess):
    """
    Calculate Bulls and Cows feedback.
    - B (Bulls): Correct digit in correct position
    - A (Cows): Correct digit but wrong position
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - bulls
    return cows, bulls

def friends_game():
    print("=== Friend's Bulls and Cows Game ===")
    print("I have chosen a secret 4-digit number with unique digits.")
    print("You will enter guesses, and I will give feedback as A (Cows) and B (Bulls).")
    print("Game ends when you guess correctly with 4 B.\n")

    # Step 1: Choose secret number
    secret = generate_secret_number()
    # If you want to set manually, uncomment below:
    # secret = input("Enter secret 4-digit number (unique digits): ").strip()

    # Debug mode: Uncomment to see secret during development
    # print(f"[DEBUG] Secret number is {secret}")

    # Step 2: Loop until game ends
    while True:
        guess = input("Enter your 4-digit guess: ").strip()

        # Validate guess
        if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
            print("Invalid guess! Must be 4 unique digits. Try again.")
            continue

        # Step 3: Calculate feedback
        a, b = calculate_feedback(secret, guess)

        # Step 4: Show feedback
        print(f"Feedback: {a} A, {b} B")

        # Step 5: Win condition
        if b == 4:
            print("\n🎉 You guessed it! The secret number was:", secret)
            break

if __name__ == "__main__":
    friends_game()
