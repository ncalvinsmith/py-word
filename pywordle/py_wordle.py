import random
import os

class Letter:    
    def __init__(self, index=None, chara=None, check=None):
        self.index = index
        self.chara = chara
        self.check = check
    def __repr__(self):
        return f"Letter(index={self.index}, chara={self.chara}, symbol={self.check})"

def yes_no(s1,s2,s3):
    answer = True
    while answer == True:
        resp = input(s1)
        resp = resp.lower()
        resp = resp[0]
        if resp == "y":
            answer = True
            break
        elif resp == "n":
            print(s2, end="")
            answer = False
        else:
            print(s3)
            
    return answer

def pywordle_play():

    print("\nLet's play pywordle!\n")
    print("A number will appear under each letter of the word you guess.")
    print("2 = correct letter and placement")
    print("1 = correct letter, incorrect placement")
    print("0 = incorrect letter or duplicate\n")
   
    while True:
    
        while True:
            try:
                wnum = int(input("How long is your word? (3-7 letters): "))
                if wnum > 7 or wnum < 3:
                    print("Only integers 3-7.\n")
                else: 
                    break
            except ValueError:   
                print("Only integers 3-7.\n") 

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
                        print("\nYour word is not in my list.")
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
                    print("\nYou are correct! You win!")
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
                print(f"The word was {word}. Better luck next time.")                    
                    
            answer = True
            while answer == True:
                resp = input("\nDo you want to play again? (y/n) ")
                resp = resp.lower()
                resp = resp[0]
                if resp == "y":
                    answer = True
                    break
                elif resp == "n":
                    print("\nGoodbye.\n")
                    answer = False
                else:
                    print("(y/n)?")
            if answer == False:
                quit()
            answer2 = True
            while answer2 == True:
                resp = input("\nDo you want to choose a new word length? (y/n) ")
                resp = resp.lower()
                resp = resp[0]
                if resp == "y":
                    answer2 = True
                    print("")
                    break
                elif resp == "n":
                    answer2 = False
                else:
                    print("(y/n)? ")
            if answer2 == True:
                new_length = True
