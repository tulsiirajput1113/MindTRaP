import random
import time
import os

DATA_FILE = "mindtrap_scores.txt"

def load_scores():
    scores = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            for line in f:
                name, score = line.strip().split(",")
                scores.setdefault(name, []).append(int(score))
    return scores

def save_score(name, score):
    with open(DATA_FILE, "a") as f:
        f.write(f"{name},{score}\n")

def choose_level():
    print("\nSelect Difficulty Level")
    print("1. Easy (1–50)")
    print("2. Medium (1–100)")
    print("3. Hard (1–200)")
    choice = input("Choice: ")

    if choice == "1":
        return 1, 50, 8
    elif choice == "2":
        return 1, 100, 6
    else:
        return 1, 200, 5

def smart_hint(secret, guess):
    if secret % 2 == 0:
        print("Hint: Number is EVEN")
    else:
        print("Hint: Number is ODD")

    if abs(secret - guess) <= 5:
        print("Hint: You are VERY CLOSE")

def play_game(player):
    low, high, attempts = choose_level()
    secret = random.randint(low, high)

    start_time = time.time()
    total_guesses = 0

    while attempts > 0:
        print(f"\nRange: {low} to {high}")
        guess = int(input("Enter your guess: "))
        total_guesses += 1

        if guess == secret:
            time_taken = round(time.time() - start_time, 2)
            score = attempts * 20

            print("\n🎉 CORRECT GUESS!")
            print("Score:", score)
            print("Time Taken:", time_taken, "seconds")
            print("Total Guesses:", total_guesses)

            save_score(player, score)
            return

        elif guess < secret:
            print("Hint: Try a higher number")
            low = guess + 1
        else:
            print("Hint: Try a lower number")
            high = guess - 1

        smart_hint(secret, guess)
        attempts -= 1
        print("Attempts left:", attempts)

    print("\n❌ GAME OVER")
    print("Correct Number was:", secret)
    save_score(player, 0)

def show_leaderboard(scores):
    print("\n🏆 LEADERBOARD (Top Scores)")
    leaderboard = []

    for name, sc in scores.items():
        leaderboard.append((name, max(sc)))

    leaderboard.sort(key=lambda x: x[1], reverse=True)

    for i, (name, score) in enumerate(leaderboard[:5], start=1):
        print(f"{i}. {name} - {score}")

def main():
    scores = load_scores()
    print("=== MINDTRAP: LOGIC-BASED NUMBER CHALLENGE ===")

    player = input("Enter Player Name: ").strip()

    while True:
        print("\n1. Play Game")
        print("2. View Leaderboard")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            play_game(player)
            scores = load_scores()
        elif choice == "2":
            show_leaderboard(scores)
        elif choice == "3":
            print("Thank you for playing MindTrap!")
            break
        else:
            print("Invalid choice")

main()
