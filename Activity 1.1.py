# ACTIVITY 1.1: STUDENT ID CARD

# Function 1: Print a line
def print_line(ch="=", width=46):
    print(ch * width)


# Function 2: Print an ID card
def print_id_card(name, id_number, program, year_level,
                  valid_until="May 2027"):

    print_line("=")
    print("       NOTRE DAME OF MARBEL UNIVERSITY")
    print("        Department of Computer Studies")
    print_line("-")

    print(f"  Name       : {name}")
    print(f"  ID Number  : {id_number}")
    print(f"  Program    : {program}")
    print(f"  Year Level : {year_level}")

    print_line("-")
    print(f"  Valid until: {valid_until}")
    print_line("=")


def main():

    print("Juan Dela Cruz's card")
    print_id_card("Juan Dela Cruz", "2026-00123", "BSCS", 1, "May 2027")

    print()

    print("print_line calls")
    print_line("*", 10)
    print_line("*")
    print_line()
    result = print_line("-", 5)
    print(f"print_line returned: {result}")

    print()

    print("Juan Miguel Guillano's card")
    print_id_card("Juan Miguel Guillano", "2026-741", "BSCS", 1)

    print()

    number = int(input("How many cards? "))
    print(f"Number of cards: {number}")


if __name__ == "__main__":
    main()