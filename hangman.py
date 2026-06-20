import random

print("=" * 40)
print("🎮 WELCOME TO HANGMAN GAME 🎮")
print("=" * 40)

words = ["python", "gaming", "music", "laptop", "coding"]
secret_word = random.choice(words)

guessed_letters = []
wrong_attempts = 6

while wrong_attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("❤️ Chances Left:", wrong_attempts)
    print("🔤 Guessed Letters:", " ".join(guessed_letters))

    if "_" not in display_word:
        print("\n🎉 CONGRATULATIONS! YOU WON THE GAME!")
        break

    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1:
        print("⚠️ Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        wrong_attempts -= 1
        print("❌ Wrong Guess!")

if wrong_attempts == 0:
    print("\n💀 GAME OVER!")
    print("The correct word was:", secret_word)

print("\n🙏 Thanks for Playing!")