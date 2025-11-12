# Temperature Converter Program
# Converts between Celsius, Fahrenheit, and Kelvin

def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit, and Kelvin."""
    
    # Convert the input temperature to Celsius first
    if from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        celsius = value

    # Convert Celsius to target unit
    if to_unit == "F":
        return (celsius * 9 / 5) + 32
    elif to_unit == "K":
        return celsius + 273.15
    else:
        return celsius

def main():
    print("=== Temperature Converter ===")
    print("Units: C for Celsius, F for Fahrenheit, K for Kelvin")
    
    value = float(input("Enter temperature value: "))
    from_unit = input("Convert from (C/F/K): ").strip().upper()
    to_unit = input("Convert to (C/F/K): ").strip().upper()
    
    # Validate input
    valid_units = {"C", "F", "K"}
    if from_unit not in valid_units or to_unit not in valid_units:
        print("Invalid unit entered! Please use C, F, or K.")
        return

    result = convert_temperature(value, from_unit, to_unit)
    print(f"{value}°{from_unit} = {result:.2f}°{to_unit}")


if __name__ == "__main__":
    main()
