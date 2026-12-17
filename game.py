import random
li=["snake","water","gun"]

i=input("you enter")
n=random.choice(li)
print("computer enter",n)

if i==n:
    print("game draw")  

elif i=="snake🐍" and n=="💧water":
    print("you win")  

elif i=="🔫gun" and n=="🐍snake":
    print("you win")   

elif i=="💧water" and n=="🔫gun":
    print("you win")         

else:
    print("computer win")
