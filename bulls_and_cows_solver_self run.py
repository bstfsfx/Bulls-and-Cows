import itertools

def get_feedback(secret, guess):
    """Compare secret and guess to return feedback (A, B)."""
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - bulls
    return cows, bulls

def filter_candidates(candidates, guess, a, b):
    """Filter possible codes based on feedback (A, B)."""
    return [
        code for code in candidates
        if get_feedback(code, guess) == (a, b)
    ]

def play_bulls_and_cows_simulated(feedback_sequence):
    # Generate all 4-digit combinations
    candidates = [''.join(p) for p in itertools.product('0123456789', repeat=4)]

    print("Starting Bulls and Cows Solver (Simulated Mode)")

    guess = "1234"
    step = 0

    for feedback in feedback_sequence:
        step += 1
        print(f"\nStep {step} - Guess: {guess}, Feedback given: {feedback}")
        a, b = feedback  # unpack tuple

        if b == 4:
            print(f"Secret number found: {guess}")
            return

        # Filter candidates based on feedback
        candidates = filter_candidates(candidates, guess, a, b)

        if not candidates:
            print("Error: No possible candidates left! Check feedback sequence.")
            return

        # Pick next guess
        guess = candidates[0]

    print("\nSimulation ended without finding the secret.")

# Example simulation
# Suppose the secret number is 1290
# Feedbacks correspond to guesses in sequence:
# 1234 -> A=1, B=1
# 1278 -> A=0, B=2
# 1290 -> A=0, B=4  (correct guess)
feedback_sequence = [
    (1, 1),  # For guess 1234
    (0, 2),  # For guess 1278
    (0, 4)   # For guess 1290 -> game ends
]

play_bulls_and_cows_simulated(feedback_sequence)
