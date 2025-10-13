# Ask user for temperature input
temperature = float(input("Enter temperature in degrees Celsius: "))

# Check temperature category
if temperature < 15:
    print("It is Cold.")
elif 15 <= temperature <= 30:
    print("It is Normal.")
else:
    print("It is Hot.")

fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit}°F")
