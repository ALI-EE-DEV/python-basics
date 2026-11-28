import math

def basic_calculator():
    print("\n--- Basic & Scientific Math ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (x^y)")
    print("6. Square Root (√x)")
    
    choice = input("Select operation (1-6): ")
    
    if choice in ['1', '2', '3', '4', '5']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if choice == '1':
            print(f"Result: {num1} + {num2} = {num1 + num2}")
        elif choice == '2':
            print(f"Result: {num1} - {num2} = {num1 - num2}")
        elif choice == '3':
            print(f"Result: {num1} * {num2} = {num1 * num2}")
        elif choice == '4':
            if num2 != 0:
                print(f"Result: {num1} / {num2} = {num1 / num2:.4f}")
            else:
                print("Error: Division by zero is not allowed!")
        elif choice == '5':
            print(f"Result: {num1}^{num2} = {math.pow(num1, num2)}")
            
    elif choice == '6':
        num = float(input("Enter number: "))
        if num >= 0:
            print(f"Result: √{num} = {math.sqrt(num):.4f}")
        else:
            print("Error: Cannot calculate square root of a negative number!")
    else:
        print("Invalid choice!")

def electrical_calculator():
    print("\n--- Electrical Engineering Tools (Ohm's Law & Power) ---")
    print("1. Calculate Voltage (V = I * R)")
    print("2. Calculate Current (I = V / R)")
    print("3. Calculate Resistance (R = V / I)")
    print("4. Calculate Electrical Power (P = V * I)")
    
    choice = input("Select electrical calculation (1-4): ")
    
    if choice == '1':
        i = float(input("Enter Current in Amperes (I): "))
        r = float(input("Enter Resistance in Ohms (R): "))
        print(f"Voltage (V) = {i * r:.2f} Volts")
    elif choice == '2':
        v = float(input("Enter Voltage in Volts (V): "))
        r = float(input("Enter Resistance in Ohms (R): "))
        if r != 0:
            print(f"Current (I) = {v / r:.4f} Amperes")
        else:
            print("Error: Resistance cannot be zero!")
    elif choice == '3':
        v = float(input("Enter Voltage in Volts (V): "))
        i = float(input("Enter Current in Amperes (I): "))
        if i != 0:
            print(f"Resistance (R) = {v / i:.2f} Ohms")
        else:
            print("Error: Current cannot be zero!")
    elif choice == '4':
        v = float(input("Enter Voltage in Volts (V): "))
        i = float(input("Enter Current in Amperes (I): "))
        print(f"Power (P) = {v * i:.2f} Watts")
    else:
        print("Invalid choice!")

def main():
    print("==========================================")
    print("⚡ Smart Python & Engineering Calculator ⚡")
    print("==========================================")
    
    while True:
        print("\nMain Menu:")
        print("1. Basic & Scientific Calculator")
        print("2. Electrical Engineering Calculator")
        print("3. Exit")
        
        mode = input("Choose mode (1/2/3): ")
        
        if mode == '1':
            basic_calculator()
        elif mode == '2':
            electrical_calculator()
        elif mode == '3':
            print("Exiting Calculator. Happy Coding!")
            break
        else:
            print("Invalid input! Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
