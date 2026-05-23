import random
import time

# List of common 5-letter words
words = [
    "apple", "tiger", "chair", "water", "beach",
    "snake", "cloud", "pizza", "light", "plant",
    "grape", "bread", "storm", "earth", "ghost",
    "robot", "sword", "music", "laugh", "smile",
    "heart", "green", "black", "white", "ocean",
    "flame", "brick", "truck", "plane", "phone",
    "mouse", "dream", "happy", "horse", "sheep",
    "zebra", "river", "candy", "table", "watch",
    "stone", "peace", "shark", "eagle", "skill",
    "dance", "juice", "sugar", "spice", "train",
    "crown", "magic", "smart", "world", "sleep"
]


def play_game():

    word = random.choice(words)

    guessed_letters = []
    correct_letters = ["_"] * len(word)

    max_attempts = 6
    wrong_attempts = 0

    time_limit = 60
    start_time = time.time()

    print("\n========================")
    print("     HANGMAN GAME")
    print("========================")
    print("Guess the 5-letter word")
    print("You have 6 wrong attempts")
    print("Time Limit: 60 seconds")

    while wrong_attempts < max_attempts and "_" in correct_letters:

        # Timer
        elapsed_time = int(time.time() - start_time)
        remaining_time = time_limit - elapsed_time

        if remaining_time <= 0:
            print("\nTime's up!")
            print("The word was:", word.upper())
            return

        print("\nWord:", " ".join(correct_letters))
        print("Wrong Attempts Left:", max_attempts - wrong_attempts)
        print("Time Left:", remaining_time, "seconds")
        print("Guessed Letters:", " ".join(guessed_letters))

        guess = input("\nEnter a letter: ").lower()

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Correct guess
        if guess in word:

            print("Correct!")

            for i in range(len(word)):
                if word[i] == guess:
                    correct_letters[i] = guess

        # Wrong guess
        else:
            wrong_attempts += 1
            print("Wrong guess!")

    # Final Result
    if "_" not in correct_letters:
        print("\nCongratulations!")
        print("You guessed the word:", word.upper())

    else:
        print("\nGame Over!")
        print("The word was:", word.upper())


# Main Loop
while True:

    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThanks for playing!")
        break