# hang man project  
import random
my_words=["potato","tomamto","chess","apple","juice"]
z_word=random.choice(my_words)
# print(z_word)
length=len(z_word)
print(z_word)

print("welcome to hang man game!! guess the letters correctly and save the POOR GUY")
lives=6
dashes=[]

for _ in range(length):
    dashes+="_"

print(dashes)
print(z_word)

not_full=True
while lives > 0 and not_full :
    ur_guess = input("Guess a letter: ").lower()

    if ur_guess in z_word:
        print("Great job!")

        for position in range(length):
            if z_word[position] == ur_guess:
                dashes[position]+= ur_guess
        if "_" not in dashes:
            print("congratulation u got the right word!!")
            not_full=False

    else:
        lives -= 1
        print(f"Wrong guess! You have {lives} lives left.")

    print(dashes)
if lives==0:
    print("GAME OVER! the poor guy is dead")
