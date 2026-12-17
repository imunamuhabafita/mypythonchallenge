# finding treasure

print("welcome to Treasure Island")
road=input("your at a cross road.where do you want to go?left or right\n")
if road=="left":
    print("u choose the right path! But there is a lake infront of you\n")
    lake=input("you come to a lake. and there is island in the middle of the lake.what will you do? wait for boat or swim\n")
    if lake=="wait":
        print("what a wise decision!! so there is a house infront of you ,and there are 3 doors\n")
        door=input("which door will you choose, RED,YELLOW OR BLUE\n")
        if door=="blue":
            print("CONGRATS! U FOUND THE TREASURE\n")
        elif door=="red":
            print("game over!! its a room full of fire\n")
        else:
            print("u lost,there are yellow frogs in there!!\n")
    else:
        print("unfortunately there is a corocodile in there , ur dead!!\n")
else:
    print("GAME OVER!! right isnt always right\n")
    
    