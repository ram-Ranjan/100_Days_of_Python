import random
from hangman_words import words
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
word_list = words

lives = 6

word = random.choice(word_list)
word_length=len(word)
# print(word)

spaces = ['_' for i in range(word_length)]
# print(spaces)

guessed_word=''.join(spaces[:])
# print(type(guessed_word))

# print(guessed_word)
correct_letters=0
already_guessed=set()

while lives!=0:
    if correct_letters == word_length:
        print("!!!!! You Win !!!!!!!!")
        break

    print(f'Word to guess: {guessed_word}')
    print("Guess a letter: ")
    letter=str(input())
    if letter in already_guessed:
        print(f'You have already guessed letter {letter}')
        print(stages[lives])
        print(f'*******************{lives}/6 LIVES LEFT********************')
        continue
    already_guessed.add(letter)

    flag=False
    for i in range(word_length):
        if letter == word[i]:
            flag=True
            correct_letters+=1
            spaces[i]=letter
            guessed_word = ''.join(spaces[:])

    if flag:
        print(guessed_word)
        print(stages[lives])
    else:
        lives-=1
        print(f'You guessed {letter}, that\'s not in the word. You lose a life')
        print(stages[lives])

    print(f'*******************{lives}/6 LIVES LEFT********************')


if lives==0:
    print("Game Over, You Lost")


