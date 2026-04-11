# #print("iman mha")
# #input("what is your name")
# #print("hello"+input("what is your name"))

# #print(len(input("what is your name")))
# #print("THIS IS THE NEW VERSION")
# #print("it isnt working")
# #name=input("what is your name")
# #print(name)

# #city=input("what is name of your city")

# #et=input("what is name of your city")
# #print(city+" "+pet)
# a=10
# b=3
# c=a
# a=b
# b=c
# print(a)
# print("hello"[0])
# # str(num_char) to change the dtatype of the numchar
# #  type(sth)     a=float(100.5)

# two_digit_number=input("enter two digit number")
# first=two_digit_number[0]
# second=two_digit_number[1]
# sum=int(first)+int(second)
# print(sum)
# weight=input("ur weight in kg")
# height=input("ur height in m")
# newh=float(height)**2
# BMI=float(weight)/(newh)
# if BMI<18.5:
#     print("ur are too skinny")
# elif BMI<=24.5:
#     print("what a normal body")
# elif BMI<=30:
#     print("ur overweight buddy")
# else :
#     print("ur obese")
# print(round(BMI,2))
# score=0
# print(f"your score is {score}")
# agenow=input("what is name of your cicurrent age")
# life=90-int(agenow)
# months=life*12
# weeks=life*52
# print(f"you are left with{months}months and {weeks} weeks only")
# print("welcome to tip calculator")
# bill=input("what was your total bill")
# per=input("what percenatge tip would you like to give 12,10, 15")
# freinds=input("how many people split the bill")
# total=float(bill)+((float(bill)*float(per))/100)
# split=total/int(freinds)
# newsplit=(round(split,2))
# pay=(f"each person should pay{newsplit}")


# day 3 of learning phython
# rollercoaster
# height=input("tell me your height")
# urheight=int(height)
# if urheight>=120:
#     print("welcome to rollercoaster game")
# else:
#     print("sorry grow first")    
# heighht=int(input("tell me ur height"))
# if heighht>=120:
#     print("ur can but the ticket but first")
#     age=int(input("tell me ur age"))
#     if age<12:
#        bill=5
#        print("its a total of $5 price")
#     elif age<=18:
#        bill=7
#        print("it is a total of $7 price")
#     elif age>=45 and age<=55:
#         print("have a nice free ride")
#     else:
#         bill=12
#         print("why are u here old man anyways pay$12")
#     photo=int(input("wanna have some pic, gonna cost additional enter 1 for yes."))
#     if photo==1:
#         bill+=3
#         print(f"$3 additional cost so total bill is {bill}")
# else:
#     print("u have to grow taller for this")


# leap year
# year=int(input("enter ur year"))
# if year%4==0:
#      if year%100==0:
#          if year%400==0:
#               print("its a leap year")
#          else:
#             print("not a leap year")
#      else:
#             print("not a leap year")       
# else:
#             print("not a leap year")


# print("welcome o pizza shop")
# size=input("what size of pizza do u want S ,M or L")
# pepperoni=input("do u wanna add peperoni Y or N")
# cheese=input("what about cheese")
# bill=0
# if size=="s":
#     bill+=15
# elif size=="m":
#     bill+=20
# else:
#     bill=25
# if pepperoni=="y":
#     if size=="s":
#         bill+=3
#     else:
#         bill+=5 
# if cheese=="y":
#     bill+=1
    
# print(f"here we go then, uur total price is {bill}")
# print("welcome to love calculator")
# urname=input("what is ur name")
# their=input("what is their name")
# ourname=urname+their
# combined=ourname.lower()
# print(combined)
# t=combined.count("t")
# r=combined.count("r")
# u=combined.count("u")
# e=combined.count("e")
# true=str(t+r+u+e)
# l=combined.count("l")
# o=combined.count("o")
# v=combined.count("v")
# e=combined.count("e")
# love=str(l+o+v+e)
# score=true+love
# newscore=int(score)
# print(score)
 
# if newscore<=10:
#     print("u gys are enemy")
# elif newscore<=11 and newscore<=50:
#     print("normal")
# else:
#     print("perfect")
  
# print("hey u are on the side of the road where do you wanna go")
# road=input("u wanted right or left")
# if road=="r":
#     lake=input("now u came across a lake, u wanted to swim or walk")
#     if lake=="swim":
#         door=input("now u are already there , and there are three doorns red, yellow and green which one is ur choice??")
#         if door=="red":
#             print("whohoo u win")
#         else:
#             print("wrong door am sorry")
#     else:
#         print("u can walk on wanter dummy")
# else:
#     print("owww what a bad decision")
# 
#  
# random number DAY FOUR
# import random
# mynum=random.randint(1,10)
# print(mynum)
# random_float=random.random()
# print(random_float)
# new=random_float*5
# print(new)
# head or tail
# import random
# toss=random.randint(0,1)
# if toss==0:
#     print("head")
# else:
#     print("tail") LIST...
# fruits=["apple","banana","cherry"]
# print(fruits[0])
# fruits.append("grape")
# extend([to store more info])
# import random
# dormates=["iman","ikram","selam","melat","yusra","sifen","helen"]
# items=len(dormates)
# bill=random.randint(0,items)
# pay=dormates[bill]
# print(f"today {pay} will pay the bill")
# fruits=["strawberries","apple"]
# veg=["carrot","onion"]
# healthy_foods=[fruits,veg] 
# import random
# methods=["rock","paper","secissor"]
# game=len(methods)
# chewata=random.randint(0,game-1)
# mine=input("rock, paper ,scissor")  
# if mine=="rock" and chewata==0:
#     print("even")
# elif mine=="rock" and chewata==1:
#     print("u lost")
# elif mine=="rock" and chewata==2:
#     print("u won")
# elif mine=="paper" and chewata==0:
#     print("u won")
# elif mine=="paper" and chewata==1:
#     print("even")
# elif mine=="paper" and chewata==2:
#     print("u lost")
# elif mine=="scissor" and chewata==0:
#     print("cu lost")
# elif mine=="scissor" and chewata==1:
#     print("u won")
# elif mine=="scissor" and chewata==2:
#     print("even")
# else:
#     print("invalid number")
# if chewata==0:
#     print("rock")
# elif chewata==1:
#     print("paper")
# else:
#     print("sissor")
# print(f"the computer chose {chewata}")


# DAY 5 
# fruit=["aaple","banana","pear"]
# for myfruit in fruit:
#     print(myfruit)
# std_height=[123,143,156,188]
# total=0
# for height in std_height:
#     total+=height
# print(total)
# no_std=0
# for stdno in std_height:
#     no_std+=1
# print(no_std)
# ave=int(total/no_std)
# print(ave)
# score = [44,66,98,100,23]
# max_score = score[0]    # assume first number is biggest
# for s in score:
#     if s > max_score:
#         max_score = s
# print(max_score)
# sum=0 
# for number in range(0,11,2):
#     sum+=number
# print(sum)
# for num in range(0,101):
#     if num%3==0 and num%5==0:
#         print(f"{num}is fizz buzz")
#     elif num%3==0:
#         print(f"{num} is fizz")
#     elif num%5==0:
#         print(f"{num}is buzz")
#     else:
#         print(f"{num}is neither divisible by 3 nor by 5")
# import random
# letters=['a','b','c','d','e','f']
# symbol=['#','%','*']
# number=['1','2','3','4']
# noletter=int(input("how many letters would u like in ur password"))
# nosymbol=int(input("how many symbol would u like in ur password"))
# nonumbers=int(input("how many numbers would u like in ur password"))
# password=[]
# for _  in range(noletter):
#      password += random.choice(letters)
# for _ in range(nosymbol):
#      password += random.choice(symbol)
# for _ in range(nonumbers):
#      password += random.choice(number)
# random.shuffle(password)
# print(f"here is your newly generated password{password}")
# mypassword=" "
# for char in password:
#      mypassword+=char
# print(f"ur password os ::::{mypassword}")



# DAY 6 FUNCTIONS n while loops
# def myfunction():
#      print("byyeeeee")
# myfunction()
# import random
# word_list=["imanimoh","banana","orange"]
# choosen_word=random.choice(word_list)

# for letter in choosen_word:
#     if letter==guess:
#         print("right")
#     else:
#         print("wrong")
# end= False
# display=[]
# for _ in choosen_word:
#       display+="_"
# while not end:
#      guess=input("guess letter for ur chosen word").lower()
#      print(f"ur chosen word is{choosen_word}")
#      print(display)
#      for position in range(len(choosen_word)):
#       letter=choosen_word[position]
#       if letter==guess:
#         display[position]=letter
#      print(display)
#      if "_" not in display:
#        end= True
#        print("congratulation u win")
# lives=6
# while not end:
#      guess=input("guess letter for ur chosen word").lower()
#      for position in range(len(choosen_word)):
#          letter=choosen_word[position]
#          if letter==guess:
#              display[position]=letter 
             
#      print(display)
#      if guess not in choosen_word:
#          lives-=1
#          print("becareful ur left with",lives)
#          if lives==0:
#              end=True
#              print("wrong answer, lves left",lives)
#              break
#      if "_" not in display:
#         print("congratulations you win")
#         break
# def myfun(name):
#       print(f"hey {name}")
# myfun("iman") 
# import math
# def paint(height,width):
#       # height=input(int("height of ur wall"))
#       # width=input(int("width of ur wall"))
#       area=height*width
#       coverage=5
#       cans= math.ceil(area/coverage)
#       print(cans)
# paint(2,4)
# paint(3,9)
# n=int(input("enter ur number please"))
# isprime=True
# def prime(number):
#       for i in range(2,n):
#             if n % i==0:
#                   isprime=False
# if isprime:
#       print("its prime")
# else:
#       print("not prime")
# alphabet = [
# 'a','b','c','d','e','f','g','h','i','j','k','l','m',
# 'n','o','p','q','r','s','t','u','v','w','x','y','z'
# ]
# direction=input("encode to encript and ecode to decrypt::")
# def encrypt():
#       encoded=""
#       text=input("enter ur message in here:::")
#       shift=int(input("type u r shift number::"))
#       for letter in text:
#             position=alphabet.index(letter)
#             new_position=position+shift
#             while new_position>len(alphabet):
#                   new_position=new_position-len(alphabet)
#             # if new_position>=len(alphabet):
#             #     new_position=new_position-len(alphabet)
#             new_letter=alphabet[new_position]
#             encoded+=new_letter
#       print(encoded) 
# def decrypt():
#       decoded=""   
#       text=input("pleaase paste ur text::") 
#       shift=int(input("type u r shift number::"))
#       for letter in text:
#              position=alphabet.index(letter)
#              former_position=position-shift
#              if former_position<=0:
#                    former_position=former_position+len(alphabet)
#              new_letter=alphabet[former_position]    
#              decoded+=new_letter   
#       print(decoded)
# if direction=="encode":
#       encrypt()
# if direction=="decode":
#       decrypt()
# with out while
# def game():
      
#       choice=int(input("enter ur choice please, 1 for encode 2 for decode"))
#       if choice!=1 and choice!=2:
#            print("wrong choice")
#       coded=""
#       text=input("enter ur message in here:::")
#       shift=int(input("type u r shift number::"))
      
#       for letter in text:
#             if letter in alphabet:
#                  position=alphabet.index(letter)
#                  if choice==1:
#                    new_position=position+shift
#                    while new_position>=len(alphabet):
#                       new_position=new_position-len(alphabet)
#                  elif choice==2:
#                   new_position=position-shift
#                   while new_position<=0:
#                       new_position=new_position+len(alphabet)
#                  new_letter=alphabet[new_position]
#                  coded+=new_letter 
#             else:
#                 coded+=letter     
#       print(coded)
         
# game()
# def game():
#     wanna_continue=True
#     while wanna_continue:
#         choice=int(input("enter ur choice please, 1 for encode 2 for decode"))
#         if choice!=1 and choice!=2:
#            print("wrong choice")
#         coded=""
#         text=input("enter ur message in here:::")
#         shift=int(input("type u r shift number::"))
#         for letter in text:
#             if letter in alphabet:
#                  position=alphabet.index(letter)
#                  if choice==1:
#                    new_position=position+shift
#                    while new_position>=len(alphabet):
#                       new_position=new_position-len(alphabet)
#                  elif choice==2:
#                   new_position=position-shift
#                   while new_position<=0:
#                       new_position=new_position+len(alphabet)
#                  new_letter=alphabet[new_position]
#                  coded+=new_letter 
#             else:
#                 coded+=letter     
#         print(coded)
#         ans=input("u still wanna continue again??")
#         if ans=="no":
#             wanna_continue=False
#             print("good  byee ")
# game()
# day 9 python dictionries
# my_dictionary= {
#     "iman":"a student at AAU",
#     "imuna":"her tg user name"
# }
# print(my_dictionary)
# print(my_dictionary["imuna"])
# to delete content my_dictionary={}
# loop i dic
# for key in my_dictionary:
#     print(key)
#     print(my_dictionary[key])
# student_score={
#     "harry":81,
#     "ron":78,
#     "iman":100,
#     "john":62,
# }
# student_grade={}
# for key i n student_score:
#  score=student_score[key]
#  if score>=91:
#    student_grade[key]="outstanding"
#  elif score>=81:
#     student_grade[key]="excellent"
#  elif score>=71:
#     student_grade[key]="good"
#  else:
#     student_grade[key]="fail"

# print(student_grade)
# travel={
#   "germany":["berlin","hamburg"],
#   "france":{"visited":["paris","lille"]}
# }
# print(travel)
# print(travel["france"])
# travel_log= [
#     {
#         "country":"france",
#         "visisted":["paris","lille"],
#         "total":12
#     },
#     {
#         "country":"germany",
#         "visitsed":["berlin","hamburg"]

#     }
# ]
# # print(travel_log[0])
# def add(country,visited,total):
#     new_country={}
#     new_country["country"]=country
#     new_country["visisted"]=visited
#     new_country["total"]=total
#     travel_log.append(new_country)

# add("russia",["mmm","ooo"],23)
# print(travel_log)
# import os
# print("heyyy welcome to bid") 
# cont=True
# # bidarray=[]
# # i should have im poerted /// from replit imprt clear
# new_bid={}
# while cont:
#     name=input("whats ur name::")
#     price=int(input("what is ur bid price"))
#     new_bid[name]=price
#     another=input("is there any other one to play??")
#     if another=="yes":
#         os.system("cls")
#     else:
#         break

# print(new_bid)
# largest=max(new_bid.values())
# print(largest)
# function with output
# DAY 10 FUNCTION WITH OUTPUT
# def titlename(fname,lname):
#     if fname=="" or lname=="":
#         return "u didnt provide info"
#     first=fname.title()
#     last=lname.title()
#     return f"{first} {last}"
# tit=titlename("","")
# print(tit)
# isleap=True
# year=int(input("enter ur year"))
# month=int(input("enter the month"))
# if month>12:
#       print("wrong numbe of month")
#       exit()
# if year%4==0:
#      if year%100==0:
#          if year%400==0:
#               isleap=True
#          else:
#             isleap=False
#      else:
#             isleap=False       
# else:
#             isleap=False
# if isleap==True:
#       days_inmonth=[31,28,31,30,31,30,31,30,31,30,31,30]
# else:
#       days_inmonth=[31,29,31,30,31,30,31,30,31,30,31,30]    

# def day(year,month):
#       """ this will ask you year and month and i t will display number of days in the month"""
#       day=days_inmonth[month-1]
#       return day
# qen=day(year,month)
# print(qen)
# n1=int(input("enter ur first number :"))
# n2=int(input("enter ur second number :"))
# def operation(a,b):
#     """ this is for basic mathematics"""
#     operation=input("options available are addition,substraction, multi and divi ")
#     if operation=="+":
#         return a+b
#     elif operation=="-":
#         return a-b
#     elif operation=="*":
#         return a*b
#     elif operation=="/":
#         return a/b
#     else:
#         return "wrong operation"
# print(operation(num1,num2))
# the above works very well , but the challege is to creat f in side dctionary
# def add(n1,n2):
#         return n1+n2
# def sub(n1,n2):
#         return n1-n2
# def mult(n1,n2):
#         return n1*n2
# def div(n1,n2):
#         return n1/n2
# my_operation= {
#     "+":add,
#     "-":sub,
#     "*":mult,
#     "/":div
# }
# for symbol in my_operation:
#         print(symbol)
# symbol=input("pick an operation from above")
# calculation=my_operation[symbol]
# answer=calculation(n1,n2)
# cont=input("type y if u wanna continue doing calculation")
# if cont=="y":
#         n3=int(input("whats ur next number"))
#         symbol=input("pick ur operation symbol again")
#         calculation=my_operation[symbol]
#         next=calculation(answer,n3)
# print(answer)
# print(next)
def calculator():
       
    n1=float(input("enter ur first number :"))
    n2=float(input("enter ur second number :"))
    def add(n1,n2):
            return n1+n2
    def sub(n1,n2):
            return n1-n2
    def mult(n1,n2):
            return n1*n2
    def div(n1,n2):
            return n1/n2
    my_operation= {
        "+":add,
        "-":sub,
        "*":mult,
        "/":div
    }
    for symbol in my_operation:
        print(symbol)
    symbol=input("pick an operation from above")
    calculation=my_operation[symbol]
    answer=calculation(n1,n2)
    con=True
    while con:  
            cont=input("type y if u wanna continue doing calculation, new for new calculation")
            if cont=="y":
                n3=int(input("whats ur next number"))
                symbol=input("pick ur operation symbol again")
                calculation=my_operation[symbol]
                answer=calculation(answer,n3)
                print(answer)
            elif cont=="new":
                con=False
                calculator()
            else:
                 print(f"final result is {answer}")
                 con=False
calculator()
        
            