import random
number= random.randint(1,20)
a=-1
guess=0
while a!=number:
    guess+=1
    a= int(input("Guess A number : "))
    if a<number:
        print("Too Low")
       
    elif a>number:
        print("Too High")
     
    else:
        print("You Guessed it in ",guess,"Guesses")
        
        
