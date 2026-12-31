import random
import os
from pywordle.aux import yes_no, play_again
from pywordle.models import Letter

def pywordle_play():

    print("\nLet's play pywordle!\n")
    print("A number will appear under each letter of the word you guess.")
    print("2 = correct letter and placement")
    print("1 = correct letter, incorrect placement")
    print("0 = incorrect letter or duplicate\n")

    while True:    
        wnum = input("How long is your word? (3-7 letters): ")
        while True:
            try:
                wnum = int(wnum)
            except ValueError:
                wnum = input("Only numbers 3-7: ")
            if wnum > 7 or wnum < 3:
                wnum = input("Only numbers 3-7: ")    
            else:
                break

        wordlist = []  
        d = os.path.dirname(os.path.abspath(__file__))
        p = os.path.join(d, 'popular.txt')
        try:
            with open(p) as file:
                for line in file:
                    clean = line.strip()
                    if len(clean) == wnum:
                        wordlist.append(clean)
        except FileNotFoundError:
            print("The dictionary is missing.")
            quit()
              
        # Create uppercase wlist from wordlist
        wlist = []
        for i in wordlist:
            j = i.upper()
            wlist.append(j)


        # Play loop for each new word.
        new_length = False
        while new_length == False:
            random.shuffle(wlist)
            word = wlist[0]
            # Guessing loop: player gets wnum+1 guesses
            guesses = wnum+1
            guess = 0
            g = 0
            pwords = []
            print(f"\nYou have {wnum+1} guesses. Good luck!\n")
            while g < guesses:
                g += 1
                guess += 1
                pword = []
                print(f"This is guess {guess} of {wnum+1}.")
                # pword input loop
                while True:
                    res = input("\nWhat is your word? ")
                    pw = res.upper()
                    if len(pw) != wnum:
                        print(f"\nYour word must be {wnum} letters.")
                        guesses += 1
                        g += 1
                    elif pw not in wlist:
                        print("\nYour word is not in my list.\n")
                        guesses += 1
                        g += 1
                    else:
                        break
                # Parse for 0, 2:
                i = 0
                for p in pw:
                    l = Letter(index=i, chara=p)
                    i += 1
                    pword.append(l)
                for p, w in zip(pword, word):
                    if p.chara == w:
                        p.check = 2
                    else:
                        p.check = 0
                # Parse for 1:
                for p, w in zip(pword, word):
                    if p.check == 0:
                        lcount = word.count(p.chara)
                        twocount = 0
                        for l in pword:
                            if l.chara == p.chara:
                                if l.check == 2 or l.check == 1:
                                    twocount += 1
                        if lcount > twocount:
                            p.check = 1
                pwords.append(pword)
                print("")
                gs = 0
                for pword in pwords:
                    gs += 1
                    print(f"{gs}:", end=" ")
                    for l in pword: 
                        print(l.chara, end=" ")
                    print("")
                    print("", end="   ")
                    for l in pword:
                        print(l.check, end=" ")
                    print("")
                win = []
                winner = False
                for p in pword:             
                    win.append(p.check)
                if 0 not in win and 1 not in win:
                    print("\nYou are correct! You win!\n")
                    winner = True
                    break
                elif g < guesses: 
                    print("\nTry again.\n")
                else:
                    print("")
                    
            if winner == True:
                print("")
            else: 
                print("You've run out of guesses.\n")
                print(f"The word was {word}. Better luck next time.\n")                    
                    
            # Ask if they want to play again
            play_again()
            print("")
            s1 = "Do you want to choose a new word length? (y/n) "
            s2 = ""
            s3 = "(y/n)? "
            answer = yes_no(s1,s2,s3)
            if answer == True:
                new_length = True
