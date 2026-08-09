import random
n=random.randint(1,100)
i=0
x=-1
while x!=n:
    x=int(input("Guess the number "))
    i+=1
    if x==n:
        print(f"you guessed in {i} tries")
        break
    elif x>n:
        print(" lower number please ")
    elif x<n:
        print(" greater number please ")

