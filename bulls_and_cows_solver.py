import itertools

def get_feedback(secret, guess):
    """
    Compare secret and guess to return (A, B):
    - B: correct digit in correct position
    - A: correct digit in wrong position
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - bulls
    return cows, bulls

def filter_candidates(candidates, guess, a, b):
    """
    Filter possible secret numbers based on feedback (A, B).
    """
    return [code for code in candidates if get_feedback(code, guess) == (a, b)]

def bulls_and_cows_solver():
    # Generate all possible 4-digit numbers with unique digits
    candidates = [''.join(p) for p in itertools.permutations('0123456789', 4)]

    print("Bulls and Cows Solver (Digits are unique, 4 digits total)")
    print("After each guess, enter feedback as 'A B' (e.g., 1 2).")
    print("Game will end when 4 B is reached.\n")

    # First guess is fixed (common strategy)
    guess = "1234"

    while True:
        print(f"My guess is: {guess}")

        # Get feedback from user
        feedback = input("Enter feedback as A B: ").strip()
        try:
            a, b = map(int, feedback.split())
        except ValueError:
            print("Invalid input! Please enter two numbers separated by space, like '1 2'.")
            continue

        # Win condition
        if b == 4:
            print(f"\n🎉 Success! The secret number is {guess}")
            break

        # Update candidate list
        candidates = filter_candidates(candidates, guess, a, b)

        if not candidates:
            print("\n❌ No possible candidates left! Check if feedback was entered correctly.")
            break

        # Next guess - just pick the first candidate
        guess = candidates[0]

if __name__ == "__main__":
    bulls_and_cows_solver()
