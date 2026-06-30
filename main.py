import random
#list of possible random words
word_list = ["strawberry","banana","orange","apple"]
#picking a word for the answer
word = random.choice(word_list)
#adding the number of underscores equivalent to 
#the number of letters in the word
guessedWord = ['_'] * len(word)
attempts = 5

while attempts > 0:
    print('\nCurrent word: ' + ' '.join(guessedWord))
#take in user input
guess = input('Guess a letter').lower()

if guess in word:
 for i in range(len(word)):
    if word[i] == guess:
       guessedWord[i] = guess
    print('Great guess!')
 else:
    attempts -= 1
    print('Wrong guess! Attempts left: ' + str(attempts))
if '_' not in guessedWord:
   print('\nCongradulations!! You guessed the word: ' + word)
   break
if attempts == 0 and '_' in guessedWord:
   print('\nYou\'ve run out of attempts! The word was: ' + word)