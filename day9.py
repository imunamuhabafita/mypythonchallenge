# bidding app
import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
clear()
bidders={}
another=True
while another:
    name=input("whats ur name? ")
    bid_amount=int(input("whats your bid amount? "))
    bidders[name]=bid_amount
    person=input("is there any other person who is waiting inline to bid?yes or no : ")
    
    if person=="yes":
        clear()
        
    elif person=="no":
        values=bidders.values()
        biggest_bid=max(values)
        big_bidder=[]
        for name in bidders:
            if bidders[name]==biggest_bid:
                big_bidder.append(name)              
        print(f"the biggest bid is {biggest_bid} by {big_bidder[0]} ")
        another=False

    

        