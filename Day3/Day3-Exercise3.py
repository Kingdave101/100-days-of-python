print("Welcome to Kingdave Pizza Deliveries")
size = input("What size of pizza do you want? S,M or L? ")
bill = 0

add_pepperoni = input("Do you want to add pepporoni? Y for yes and N for No ")
extra_cheese = input("Do you want extra cheese? Y for Yes and N for No ")

if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("Error! Please enter S, M or L")

if add_pepperoni == "Y":
    if size == "S":
        bill += 2
    if size == "M" or "L":
        bill += 3
    if extra_cheese == "Y":
        bill += 1

print (f"Your final bill is ${bill}")