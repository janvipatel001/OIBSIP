print("================================")
print("       BMI CALCULATOR")
print("================================")

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in cm: "))

    if weight <= 0 or height <= 0:
        print("Please enter valid positive values.")

    else:
        height_in_meters = height / 100

        bmi = weight / (height_in_meters ** 2)

        print("\nYour BMI is:", round(bmi, 2))

        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal weight")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            
            print("Category: Obese")

except ValueError:
    print("Please enter numbers only.")

print("\nThank you for using BMI Calculator!")