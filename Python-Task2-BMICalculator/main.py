def bmicalculator():
    while True:
        try:
            weight = float(input("Weight: "))
            validate(weight)
            
            height = float(input("height: "))
            validate(height)
            
            break
        
        except ValueError as e:
            print(e)
            
    result = calculate_bmi(weight, height)
    return categorize(result)


def validate(value):
    if value <= 0:
        raise ValueError("Value must be greater than zero")


def calculate_bmi(weight, height):
    bmi = weight / (height**2)
    return round(bmi, 2)


def categorize(bmi_value):
    if bmi_value < 18.5:
        return "Underwieght"
    elif bmi_value < 25:
        return "Normal"
    elif bmi_value < 30:
        return "Overweight"
    else:
        return "Obese"


print(bmicalculator())