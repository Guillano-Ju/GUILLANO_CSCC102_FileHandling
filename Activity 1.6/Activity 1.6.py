# LAB 1.6: TEMPERATURE TABLE
# CSCC 103 - Intermediate Programming

# Function 1: Print Table Header
def print_table_header():
    print("  Celsius     Fahrenheit")
    print("  -------     ----------")


# Function 2: Print Celsius to Fahrenheit Conversion
def print_conversion(celsius):
    fahrenheit = celsius * 9 / 5 + 32
    print(f"  {celsius:>5.1f}       {fahrenheit:>7.1f}")


# Function 3: Print Conversion Table
def print_conversion_table(start=0, end=100, step=20):
    print_table_header()

    for celsius in range(start, end + 1, step):
        print_conversion(celsius)


# MAIN PROGRAM
def main():

    # First function call
    print("print_conversion_table()")
    print_conversion_table()
    print()

    # Second function call
    print("print_conversion_table(20, 40, 5)")
    print_conversion_table(20, 40, 5)
    print()

    # Third function call
    print("print_conversion_table(-10, 30)")
    print_conversion_table(-10, 30)


# Execute the program
if __name__ == "__main__":
    main()