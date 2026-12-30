import random
from pywo.aux import yes_no, play_again
from pywo.models import Letter

def pywordle():

    print("Let's play wordle!\n")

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
                print("")
                break

        wordlist = []  
        d = os.path.dirname(os.path.abspath(__file__))
        p = os.path.join(d, 'rules.txt')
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
        
        # Explain the numbers
        print("\nA number will appear under each letter of the word you guess.")
        print("2 = correct letter and placement")
        print("1 = correct letter, incorrect placement")
        print("0 = incorrect letter or duplicate\n")

        # Play loop for each new word.
        while True:
            random.shuffle(wlist)
            word = "HASTY" #wlist[0] ### temp!!!
            pword = []
            # Guessing loop: player gets wnum+1 guesses
            print(f"You have {wnum+1} guesses. Good luck!\n")
            for g in range(wnum+1):
                compare = ""
                comp = ""
                # pword input loop
                while True:
                    res = input("What is your word? \n")
                    pw = res.upper()
                    if len(pw) != wnum:
                        print(f"\nYour word must be {wnum} letters.")
                    elif pw not in wlist:
                        print("\nYour word is not in my list.")
                    else:
                        break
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
                for p, w in zip(pword, word):
                    if p.chara in word:
                        lcount = word.count(p.chara)
                        twocount = 0
                        for l in pword:
                            if pword.check == 2 or pword.check == 1:
                                twocount += 1
                        if lcount > twocount:
                            p.check = 1
                for l in word:
                    print(l, end=" ")
                for p in pword: 
                    print(p.chara, end=" ")
                for p in pword:
                    print(p.check, end=" ")
                
                
                if for p in pword p.check=2:
                    print("\nYou are correct! You win!\n")
                else: 
                    print("\nTry again.\n")    
                    
            if for p in pword p.check=2:
                print("\nYou are correct! You win!\n")        
            else:
                print("\nYou've run out of guesses.\n")
                print(f"The word was {word}.\n")
            
            # Ask if they want to play again
            play_again()
            # Then ask if they want to chose a new word length
            s1 = "Do you want to chose a new word length? (y/n) "
            s2 = "Goodbye."
            s3 = "(y/n)? "
            answer = yes_no(s1,s2,s3)
            if answer == True:
                print("")  
                
pywordle()
