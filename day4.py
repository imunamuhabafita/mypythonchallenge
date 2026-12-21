# rock ,paper,scissor
import random

print("welcome to THE ROCK,PAPER,SCISSOR game!!")

you=int(input("choose 0 for rock, 1 for paper and 2 for scissor: "))

computer=random.randint(0,2)


if computer==0 and you==1:
    print("computer chooses :rock")
    print("u win!")
elif computer==0 and you==2:
    print("computer chooses :rock")
    print("u lost!")
elif computer==1 and you==0:
    print("computer chooses :paper")
    print("u lost")
elif computer==1 and you==2:
    print("computer chooses :paper")
    print("u win!!")
elif computer==2 and you==0:
    print("computer chooses :scissor")
    print("u win!!")
elif computer==2 and you==1:
    print("computer chooses :scissor")
    print("u lost")
elif computer==you:
    print(f"computer chooses {you}")
    print("thats a draw")
else:
    print("u entered invalid number")