Here is a clean, well-structured **README.md** that you can directly use for your GitHub repo.
It explains the purpose, features, usage, and future development clearly and professionally.

---

# 🐂🎯 Bulls & Cows — Two-Portion Guessing Game (Basic Version)

This project implements a **complete two-person Bulls & Cows (a.k.a. Mastermind)** guessing system, written in Python.
It is designed as a **starter version** that will later evolve into GUI versions, difficulty levels, AI vs AI mode, and more.

This repository contains **two separate components**:

1. **Portion One — Question Game (Code Maker)**
2. **Portion Two — Solver Game (Code Breaker)**

Together, they form a fully playable Bulls & Cows game that two people (or AI + human) can play together.

---

## 🎮 Game Description

**Bulls and Cows** is a classic 4-digit guessing game:

* Each secret code contains **4 digits**, all **unique**.
* A guess receives feedback in the form:

  * **Bulls (B)** → Correct digit in the **correct** position
  * **Cows (A)** → Correct digit in the **wrong** position

Example:
Secret: `5678`, Guess: `5763` → `2 A, 1 B`

---

# 📦 Project Structure

```
/project
│
├── bulls_and_cows.py        # Portion One: Code Maker (Question Game)
├── bulls_and_cows_solver.py         # Portion Two: Code Breaker (Answer/Solver)
└── README.md              # This file
```

---

# ✨ Portion One: Friend’s Game (Code Maker)

This script acts as the **host** of the game.
It:

* Generates (or accepts) a **secret 4-digit unique code**
* Receives guesses from the player or solver
* Calculates and returns correct **A (Cows)** and **B (Bulls)** feedback
* Ends when the guess reaches **4 Bulls** (correct solution)

Run:

```bash
python3 friends_game.py
```

You will manually type guesses, and it will output the correct feedback.

---

# 🤖 Portion Two: Solver (Code Breaker)

This script acts as an **AI solver**, playing the guessing game logically:

* Generates the first guess
* Prompts you to enter the feedback (`A B`)
* Filters all impossible candidates
* Computes the next best guess
* Repeats until it reaches **4 Bulls** and finds the secret number

Run:

```bash
python3 solver_game.py
```

For each guess it prints, you enter:

```
A B
```

Example:

```
0 1
2 1
0 4
```

---

# 🧑‍🤝‍🧑 How to Play as a Two-Person Game

1. **Player 1 (Code Maker)**
   Runs `friends_game.py`, sets a secret number, and provides feedback for each guess.

2. **Player 2 (Code Breaker)**
   Runs `solver_game.py` and enters the feedback given by Player 1.

3. Repeat until the solver finds the correct code.

This replicates a **real human-vs-AI game**, or two humans assisting the AI.

---

# 🧱 Future Development Plan

This repository is intended as **Version 1 — the basic/terminal version**.

Future planned upgrades include:

### ✔ GUI Version (Tkinter / PyQt / Pygame)

* Interactive interface
* Buttons, input boxes, animations
* Visual display of cows/bulls

### ✔ Multiple Difficulty Levels

* Easy: 4 digits, unique
* Medium: Allow repeated digits
* Hard: 5–6 digits
* Expert: Hide number length

### ✔ Auto Play (AI vs AI)

* Solver automatically plays against random secret codes
* Statistical performance tracking

### ✔ Mobile or Web Version

* HTML/JS version
* iOS/Android version using Python frameworks

### ✔ Improved Solver Algorithms

* Knuth 5-guess algorithm
* Heuristic optimization
* Minimax pruning

Each improvement will become a **new version tag** or **branch** in GitHub.

---

# 🚀 Purpose of This Repository

* Provide a clean and simple **reference implementation** of Bulls & Cows
* Serve as a starting point for building a **more advanced game**
* Demonstrate separation of roles:

  * Code Maker (feedback provider)
  * Code Breaker (solver)
* Create a foundation for:

  * GUI development
  * Difficulty systems
  * AI testing
  * Educational demonstrations
  * Algorithm benchmarking


---

# 🙌 Contributions

Pull requests, improvements, and feature suggestions are welcome!
This is the **early basic version**, and more features will be added gradually.

---

