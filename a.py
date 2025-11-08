def convert_temperature(value, unit):
    if unit == 'F':
        converted = (value - 32) * 5 / 9
    elif unit == 'C':
        converted = (value * 9 / 5) + 32
    else:
        return "Invalid unit. Please enter 'F' for Fahrenheit or 'C' for Celsius."
    return round(converted, 2)
temp = float(input("Enter the temperature value: "))
unit = input("Enter the unit (F for Fahrenheit, C for Celsius): ").upper()
result = convert_temperature(temp, unit)
print("Converted temperature:", result)
