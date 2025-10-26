print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give?"))
before_split = bill + (tip/100)*bill
split = int(input("How many people to split the bill with?"))
to_pay = round(before_split/split,2)
print(f"Each person should pay: ${to_pay}")