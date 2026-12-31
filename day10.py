# functions with out put,calculator projrct
import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
clear()

def addition(first_num,second_num):
    """adds the numbers and give the sum"""
    result= first_num + second_num
    return result
def substraction(first_num,second_num):
    """substract the numbers and give the difference"""
    result= first_num - second_num
    return result
def multiplication(first_num,second_num):
    """multiply the numbers and give the product"""
    result= first_num * second_num
    return result
def devision(first_num,second_num):
    """devide the numbers by the second number"""
    if second_num==0:
        print("invalid devision")
        
    else:
        result= first_num / second_num
        return result


output=0
cont=True
while cont:
    
    first=float(input("whats the first number? "))
    operator=input("pick an operator '+' '-' '*' '/': ")
    second=float(input("whats the next number? "))

    if operator=="+":
        result=output+addition(first,second)
        print(result)
    elif operator=="-":
        result=output-substraction(first,second)
        print(result)
    elif operator=="*":
        result=output*multiplication(first,second)
        print(result)
    elif operator=="/":
        if second==0:
            print("invalid result")
            continue
        else:
            result=output/devision(first,second)
            print(result)
    else:
        print("wrong operator, please insert carefully")
    
    again=input(f"type 'y' to continuewith {result} and 'n' for new calculation, 'end' to end the program:" )

    if again=='y':
        output=result
    elif again=='n':
        output=0
        clear()
    else:
        cont=False
        
        
        
    
        




