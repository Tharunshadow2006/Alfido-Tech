# Import random module for generating random numbers
import random

def number_guessing_game():
    # Generate a random number between 1 and 100
    number_to_guess = random.randint(1, 100)
    # Initialize attempt counter and set maximum attempts
    attempts = 0
    max_attempts = 10

    # Display welcome message and game instructions
    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    # Main game loop - continues until max attempts are reached
    while attempts < max_attempts:
        try:
            # Get user's guess and increment attempt counter
            guess = int(input("Enter your guess: "))
            attempts += 1

            # Validate that guess is within the valid range
            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100.")
                continue

            # Provide feedback based on the guess
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
                break
        except ValueError:
            # Handle invalid input (non-integer values)
            print("Invalid input. Please enter a valid integer.")

    # Check if player has run out of attempts
    if attempts == max_attempts:
        print(f"Sorry, you've used all your attempts. The number was {number_to_guess}.")