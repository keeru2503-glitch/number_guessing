
import random

print("===== Number Guessing Game V3 =====")

total_score = 0

while True:

    # Difficulty Selection
    print("\nSelect Difficulty:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    while True:

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            max_number = 10
            max_attempts = 5
            base_points = 10
            difficulty = "Easy"
            break

        elif choice == "2":
            max_number = 50
            max_attempts = 7
            base_points = 20
            difficulty = "Medium"
            break

        elif choice == "3":
            max_number = 100
            max_attempts = 10
            base_points = 30
            difficulty = "Hard"
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

    # Generate Random Number
    secret_number = random.randint(1, max_number)

    attempts = 0
    round_score = 0

    print(f"\nDifficulty: {difficulty}")
    print(f"I have chosen a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts.")
    print("Can you guess it?")

    # Guessing Loop
    while True:

        try:
            guess = int(input("\nEnter your guess: "))

            # Validate Guess
            if guess < 1 or guess > max_number:
                print(f"Please enter a number between 1 and {max_number}.")
                continue

            # Count Attempts
            attempts += 1

            print(f"Attempts remaining: {max_attempts - attempts}")

            # Check Guess
            if guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                unused_attempts = max_attempts - attempts
                bonus_points = unused_attempts * 2

                round_score = base_points + bonus_points
                total_score += round_score

                print(f"\nCongratulations! You guessed it in {attempts} attempts.")
                print(f"Base points: {base_points}")
                print(f"Bonus points: {bonus_points}")
                print(f"Round score: {round_score}")
                break

            # Maximum Attempts Check
            if attempts == max_attempts:
                print("\nGame Over! You've used all your attempts.")
                print(f"The correct number was {secret_number}.")
                print("Round score: 0")
                break

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    # Display Total Score
    print(f"\nYour total score: {total_score}")

    # Play Again
    play_again = input("\nDo you want to play again? (y/n): ").lower()

    if play_again != "y":
        print("\n===== Game Summary =====")
        print(f"Final Total Score: {total_score}")
        print("Thanks for playing!")
        break
