height = float(input("What is your height in m?"))
weight = float(input("What is your BMI in weight?"))

BMI = (round(weight) / float(height) ** 2)
if BMI < 18.5:
    print(f"Your bmi is {BMI}, you are underweight.")
elif BMI < 25:
    print(f"Your bmi is {BMI}, you are normal weight.")
elif BMI <30:
    print(f"Your bmi is {BMI}, you are overweight.")
elif BMI < 35:
    print(f"Your BMI is {BMI}, you are obese.")
else:
    print(f"Your BMI is {BMI}, ")