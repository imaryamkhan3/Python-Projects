
import random 

choose=["s","w","g"]
default=random.choice(choose)

i=input("Enter your choice s for snake , w for water , g for gun : ")
print(f"Computer choose {default}")
if(i==default):
    print("its a tie ")
elif(default=="w" and i=="s"):
    print("u won ")
elif(default=="w" and i=="g"):
    print(" u lost ")
elif(default=="s" and i=="w"):
    print(" u lost  ")
elif(default=="s" and i=="g"):
    print(" u won ")
elif(default=="g" and i=="w"):
    print(" u won ")
elif(default=="g" and i=="s"):
    print(" u lost ")
else:
    print(" something went wrong ")