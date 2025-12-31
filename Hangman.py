import random

# Predefined word list
words = ["python", "hangman", "coding", "program", "computer"]

# Randomly select a word
chosen_word = random.choice(words)
word_display = ["_"] * len(chosen_word)

attempts = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game")
print("Guess the word letter by letter")

# Main game loop
while attempts > 0 and "_" in word_display:
    print("\nWord:", " ".join(word_display))
    print("Remaining attempts:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one alphabet")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed this letter")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                word_display[i] = guess
        print("✅ Correct guess")
    else:
        attempts -= 1
        print("❌ Wrong guess")

# Game result
if "_" not in word_display:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("\n💀 Game Over! The word was:", chosen_word)
