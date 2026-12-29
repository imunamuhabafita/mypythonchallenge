# CEASAR CIPHER
# the built in index( )function is the key in here
alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]

cont=True

while cont:
    choice=input("type 'encode' to encrypt and 'decode' to decrypt:")
    text=input("text tour message: ")
    shift=int(input("how many shifts: "))
    length=len(text)
    encoded=" "
    decoded=" "
    
    if choice=="encode":
        for letter in text:
            position=alphabets.index(letter)
            new_position=position+shift
            encoded+=alphabets[new_position]
                
        print(f"this is ur encoded message{encoded}")
    elif choice=="decode":
         for letter in text:
                position=alphabets.index(letter)
                new_position=position-shift
                decoded+=alphabets[new_position]
         print(f"this is ur decoded message{decoded}")
   
    else:
        print("wrong command!!")
    again=input("type 'yes' to go again,otherwise type 'no'.").lower()
    if again=="no":
        cont=False