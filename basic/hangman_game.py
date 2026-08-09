import random

list=["hack","python","hello"]

word=random.choice(list)
attempts=0
display="" 
guessed=""
while attempts<=6 :

    for letter in word:
          if letter in guessed:
               display+=letter
          else:
            display+="_"
    if(display==word):
      print(" u won ")
     
    g=input("guess the word ")
    if g in guessed:
        print(" already guessed ")
    attempts+=1
     
