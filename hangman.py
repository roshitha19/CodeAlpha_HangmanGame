import random

words = ["python", "coding", "intern", "alpha", "laptop"]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("=" * 40)
print("🎮 HANGMAN GAME")
print("=" * 40)

while wrong_guesses < max_wrong_guesses:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print(f"Remaining Chances: {max_wrong_guesses - wrong_guesses}")

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Enter only one letter!")
        continue

    if guess in guessed_letters:
        print("⚠️ Letter already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct!")
    else:
        wrong_guesses += 1
        print("❌ Wrong!")

    if all(letter in guessed_letters for letter in word):
        print("\n🎉 YOU WON!")
        print("The word was:", word)
        break

else:
    print("\n💀 GAME OVER!")
    print("Correct word was:", word)