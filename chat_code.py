def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def get_temperature(selection):
    while True:
        try:
            if selection == "1":
                temp_input = input("\nEnter the temperature in Celsius to convert to Fahrenheit: ").strip()
                temp = float(temp_input)
                unit = "°C"
            else:
                temp_input = input("\nEnter the temperature in Fahrenheit to convert to Celsius: ").strip()
                temp = float(temp_input)
                unit = "°F"

            # Confirmation loop
            while True:
                confirm = input(f'\nYou entered {temp}{unit}.\nPress Enter to continue, or type "2" to re-enter: ').strip()
                if confirm == "2":
                    break  # breaks confirmation loop, restart temperature input loop
                elif confirm == "":
                    return temp  # confirmed, return temperature
                else:
                    print(f'\n"{confirm}" is not a valid entry. Please press Enter to continue, or type "2" to re-enter.')

            # If user typed '2', outer loop continues for re-entry
        except ValueError:
            print(f'\n"{temp_input}" is an invalid temperature. Please enter a valid number.')

def get_decimal_places():
    while True:
        decimals_input = input("\nHow many decimal places do you want in the conversion? (0-10, or press Enter for default 2): ").strip()
        if decimals_input == "":
            return 2
        try:
            decimals = int(decimals_input)
            if 0 <= decimals <= 10:
                return decimals
            else:
                print(f'\n"{decimals_input}" is outside the valid range. Please enter a number between 0 and 10.')
        except ValueError:
            print(f'\n"{decimals_input}" is not a valid integer. Please enter a number.')

def main():
    while True:
        print("\nTemperature Converter Tool")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Exit")

        selection = input("Choose your conversion (1-2), or 3 to exit: ").strip()

        if selection == '3':
            print("\nExiting Program. Goodbye!\n")
            break

        if selection not in ["1", "2"]:
            print(f'\n"{selection}" is an invalid response. Please enter 1, 2, or 3.')
            continue

        temp = get_temperature(selection)
        decimals = get_decimal_places()

        if selection == "1":
            converted = celsius_to_fahrenheit(temp)
            print(f'\n{temp}°C is {converted:.{decimals}f}°F')
        else:
            converted = fahrenheit_to_celsius(temp)
            print(f'\n{temp}°F is {converted:.{decimals}f}°C')

if __name__ == "__main__":
    main()
