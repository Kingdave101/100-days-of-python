import random

name_string = input("Give me everybody's names, seperated by a comma. \n")
names = name_string.split(", ")

print(names)
num_names = len(names)
bill_index = random.randint(0, num_names - 1)
bill_name = names[bill_index]
print(bill_name + "is going to pay the bill")