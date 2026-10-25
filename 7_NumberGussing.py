import random

print("--- Number Guessing Game ---")
print("Type 'q' or 'quit' at any time to exit.\n")

while True:
    number = random.randint(1, 10)
    user_input = input("Guess a number between 1 and 10 (or 'q' to quit): ")
    
    # Check if the user wants to quit
    if user_input.lower() in ['q', 'quit']:
        print("Thanks for playing! Goodbye.")
        break
    
    # Convert input to integer since it's not 'q'
    try:
        guess = int(user_input)
    except ValueError:
        print("Please enter a valid number or 'q' to quit.\n")
        continue

    # Check the guess
    if guess == number:
        print("🎉 Congratulations! You guessed the number.\n")
    else:
        print(f"❌ Sorry, the number was {number}.\n")