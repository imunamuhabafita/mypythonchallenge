# # tip calculator
print("Welcome to tip calculator!")
bill=float(input("whats ur total bill?$"))
people=int(input("how many people to split the bill?"))
tip_percentage=int(input("what percentage tip would you like to give?10,20 or 15?"))
tip=(bill*tip_percentage)/100
total_cost=(bill+tip)/people
print(f"each person should pay${total_cost}")


# how does rounding works in python