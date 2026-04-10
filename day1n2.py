print("iman mha")
input("what is your name")
print("hello"+input("what is your name"))

print(len(input("what is your name")))
print("THIS IS THE NEW VERSION")
print("it isnt working")
name=input("what is your name")
print(name)

city=input("what is name of your city")

pet=input("what is name of your city")
print(city+" "+pet)
a=10
b=3
c=a
a=b
b=c
print(a)
print("hello"[0])
# str(num_char) to change the dtatype of the numchar
#  type(sth)     a=float(100.5)

two_digit_number=input("enter two digit number")
first=two_digit_number[0]
second=two_digit_number[1]
sum=int(first)+int(second)
print(sum)
weight=input("ur weight in kg")
height=input("ur height in m")
newh=float(height)**2
BMI=float(weight)/(newh)
if BMI<18.5:
    print("ur are too skinny")
elif BMI<=24.5:
    print("what a normal body")
elif BMI<=30:
    print("ur overweight buddy")
else :
    print("ur obese")
print(round(BMI,2))
score=0
print(f"your score is {score}")
agenow=input("what is name of your cicurrent age")
life=90-int(agenow)
months=life*12
weeks=life*52
print(f"you are left with{months}months and {weeks} weeks only")
print("welcome to tip calculator")
bill=input("what was your total bill")
per=input("what percenatge tip would you like to give 12,10, 15")
freinds=input("how many people split the bill")
total=float(bill)+((float(bill)*float(per))/100)
split=total/int(freinds)
newsplit=(round(split,2))
pay=(f"each person should pay{newsplit}")