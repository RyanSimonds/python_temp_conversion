## - C to F Conversion
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

## 2: While Loop - Outer while - Keep asking user to make a choice
while True:

    ## a) Print Options
    print("\nTemperature Converter Tool")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")
    
    ## b) Prompt the User to select an Option
    selection = input("Choose your conversion (1-2), or 3 to exit: ").strip()

    ## i. Check User's selected option
    if selection == '3':
        print("\nExiting Program.\n")
        break
    
    ## - Conversion: Continue
    if selection not in ["1","2"]:
        print(f'\n"{selection}" is an invalid response. Please enter 1 or 2 for proper conversion, or 3 to exit.')
        continue    

    ## c) Prompt the User to enter the number
    ## i. While Loop Check if User's Input is Numeric
    while True:
        try:
            if selection == "1":
                temperature_input = input("\nEnter the temperature in Celsius to convert to Fahrenheit: ").strip()
                temperature_c = float(temperature_input)

                ##confirming temperature inputted is correct
                while True:
                    confirm = input(f'\nYou entered {temperature_c}°C.\nPress Enter to continue, or type "2 + Enter" to re-enter: ').strip()
                    if confirm == "2":
                        ## Re-enter temperature, so break confirmation Loop, but not the outer input Loop
                        break ## breaks confirmation Loop, outer Loop repeats for temperature input
                    elif confirm == "":
                        ## Input confirmed breaks both Loops to continue program
                        break ## breaks confiramtion loop
                    else:
                        print(f'\n"{confirm}" is not a valid entry. Please press Enter to continue, or "2 + Enter" to re-enter.')
                if confirm == "":
                    break ## breaks outer input Loop (to continue)   

            elif selection == "2":
                temperature_input = input("\nEnter the temperature in Fahrenheit to convert to Celsius: ").strip()
                temperature_f = float(temperature_input)

                ##confirming temperature inputted is correct
                while True:
                    confirm = input(f'\nYou entered {temperature_f}°F.\nPress Enter to continue, or type "2 + Enter" to re-enter: ').strip()
                    if confirm == "2":
                        ## Re-enter temperature, so break confirmation Loop, but not the outer input Loop
                        break ## breaks confirmation Loop, outer Loop repeats for temperature input
                    elif confirm == "":
                        ## Input confirmed breaks both Loops to continue program
                        break ## breaks confiramtion loop
                    else:
                        print(f'\n"{confirm}" is not a valid entry. Please press Enter to continue, or "2 + Enter" to re-enter.')
                if confirm == "":
                    break ## breaks outer input Loop (to continue)    
        except ValueError:
            print(f'\n"{temperature_input}" is an invalid temperature. Please enter a number.')

    ## d) decimal tracker
    while True:
        decimals_input = input("\nHow many decimal places do you want in the conversion? (0-10, or press Enter for default 2): ").strip()
        if decimals_input == "":
            decimals = 2
            break
        try:
            decimals = int(decimals_input)
            if 0 <= decimals <= 10:
                break 
            else:
                print(f'\n"{decimals_input}" is outside the prompted range. Please enter a number between 0 and 10.')
        except ValueError:
            print(f'\n"{decimals_input}" is an invalid input. Please enter a valid integer.')

    
    ## e) Print Conversions
    if selection == "1":
        print(f'\n\n{temperature_c}°C is {celsius_to_fahrenheit(temperature_c):.{decimals}f}°F')
    elif selection == "2":
        print(f'\n\n{temperature_f}°F is {fahrenheit_to_celsius(temperature_f):.{decimals}f}°C')