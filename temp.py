try:
    temp = float(input("Enter temperature in degrees Celsius: "))

    if temp < 15:
        print("The weather is Cold.")
    elif 15 <= temp <= 30:
        print("The weather is Normal.")
    else:
        print("The weather is Hot.")

except ValueError:
    print("Invalid input. Please enter a numeric value.")