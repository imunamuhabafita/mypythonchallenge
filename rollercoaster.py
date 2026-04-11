# day 3 of learning phython
# rollercoaster
height=int(input("tell me your height"))
if height>=120:
    print("u canride,but  ticket first please ")
    age=int(input("tell me ur age"))
    if age<12:
       bill=5
       print("its a total of $5 price")
    elif age<=18:
       bill=7
       print("it is a total of $7 price")
    elif age>=45 and age<=55:
        print("have a nice free ride")
    else:
        bill=12
        print("why are u here old man anyways pay$12")
    photo=int(input("wanna have some pic, gonna cost additional enter 1 for yes."))
    if photo==1:
        bill+=3
        print(f"$3 additional cost so total bill is {bill}")
else:
    print("u have to grow taller for this")