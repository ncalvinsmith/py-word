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
            print(s2)
            answer = False
        else:
            print(s3)
            
    return answer

def play_again():
    s1 = "Do you want to play again? (y/n) "
    s2 = "Goodbye."
    s3 = "(y/n)? "
    answer = yes_no(s1,s2,s3)
    if answer == False:
        quit()
