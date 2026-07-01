import random


while True:
    a=int(input("enter the top of the range :"))
    if a<=0:
        print("enter Positive number!!?: ")
        continue
    else:
        break

r=random.randint(0,a)
print(r)


guess=0
while True:
    guess+=1
    b=int(input("guess the number?>?:"))
    if b>r:
        print("you are above the number")
    else:
        print("you are below the number")
    if b==r:
        print("you got it!!")
        break
    else:
        # guess+=1(if we are using guess here then ,upside guess=1)
        continue
    
print("you got it in" ,guess, "guesses")

