import random
import time
import os

LEADERBOARD_FILE = "leaderboard.txt"


# ---------------------------
# Load leaderboard
# ---------------------------
def load_leaderboard():
    leaderboard = []
    if os.path.exists(LEADERBOARD_FILE):
        with open(LEADERBOARD_FILE, "r") as file:
            for line in file:
                name, score = line.strip().split(",")
                leaderboard.append((name, int(score)))
    return sorted(leaderboard, key=lambda x: x[1], reverse=True)


# ---------------------------
# Save score
# ---------------------------
def save_score(name, score):
    with open(LEADERBOARD_FILE, "a") as file:
        file.write(f"{name},{score}\n")


# ---------------------------
# Show leaderboard
# ---------------------------
def show_leaderboard():
    leaderboard = load_leaderboard()

    print("\n🏆 LEADERBOARD 🏆")
    if not leaderboard:
        print("No scores yet!")
        return

    for i, (name, score) in enumerate(leaderboard[:5], start=1):
        print(f"{i}. {name} - {score} points")


# ---------------------------
# Difficulty settings
# ---------------------------
def choose_difficulty():
    print("\nChoose Difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-500, 5 attempts)")

    while True:
        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            return 50, 10
        elif choice == "2":
            return 100, 7
        elif choice == "3":
            return 500, 5
        else:
            print("Invalid choice. Try again!")


# ---------------------------
# Main Game Logic
# ---------------------------
def play_game():
    print("\n🎮 Welcome to the Ultimate Number Guessing Game 🎮")
    name = input("Enter your name: ")

    max_number, attempts = choose_difficulty()
    secret_number = random.randint(1, max_number)

    score = attempts * 10

    print(f"\nI'm thinking of a number between 1 and {max_number}...")
    time.sleep(1)

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"\nAttempt {attempt}/{attempts}: Enter your guess: "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue

        difference = abs(secret_number - guess)

        if guess == secret_number:
            print("\n🎉 Congratulations! You guessed the correct number!")
            reward_messages = [
                "🔥 You're a genius!",
                "🚀 Amazing prediction skills!",
                "🏅 You deserve a trophy!",
                "😎 Master guesser!"
            ]
            print(random.choice(reward_messages))

            score -= (attempt - 1) * 5
            print(f"Your score: {score}")

            save_score(name, score)
            break

        elif difference <= 5:
            print("🔥 Very close!")

        elif guess < secret_number:
            print("📉 Too low!")

        else:
            print("📈 Too high!")

    else:
        print(f"\n💀 Game Over! The correct number was {secret_number}")
        print("Better luck next time!")


# ---------------------------
# Main Menu
# ---------------------------
def main():
    while True:
        print("\n========== MENU ==========")
        print("1. Play Game")
        print("2. View Leaderboard")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            play_game()

        elif choice == "2":
            show_leaderboard()

        elif choice == "3":
            print("Thanks for playing! 👋")
            break

        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()