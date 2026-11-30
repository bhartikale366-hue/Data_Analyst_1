weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

if weight <= 0 or height <= 0:
    print("Weight and height must be greater than zero.")
else:
    bmi = weight / (height * height)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obesity"

    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category: {category}")
