import random

def scramble(word):
    letters = list(word)
    random.shuffle(letters)
    return "".join(letters)

print("! Welcome To Word Scrambling Game !")

def difficulty(level):
    easy_w = ["tree","boy","girl","chair","apple","bike","cycle"]
    medium_w = ["funny","trash","expire","cricket","perfect","thrill"]
    difficult_w = ["tranquil","disembowel","juxtapose","extraordinary","supercalifragilisticexpialidocious"]

    if level == "easy":
        word = random.choice(easy_w)
    elif level == "medium":
        word = random.choice(medium_w)
    else:
        word = random.choice(difficult_w)

    return word

level = input("Choose difficulty (easy/medium/hard): ").lower()

word = difficulty(level)
scrambled_word = scramble(word)

print("Scrambled word:", scrambled_word)

attempts = 3

while attempts > 0:
    guess = input("Guess the word: ").lower()

    if guess == word:
        print("Correct! You won :)")
        break
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

if attempts == 0:
    print("You lost ! The word was:", word)