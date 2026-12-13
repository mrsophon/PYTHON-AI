
# BMI Calculator

# Step 1: Get user's weight and height
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (meters): "))

# Step 2: Calculate BMI
bmi = weight / (height ** 2)

# Step 3: Display the BMI result
print("\nYour BMI is:", round(bmi, 2))

# Step 4: Display BMI category
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal weight")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obesity")
