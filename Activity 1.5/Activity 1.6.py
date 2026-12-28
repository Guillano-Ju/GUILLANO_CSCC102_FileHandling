# Lab 1.5: Multiplication Table

def print_line(ch="=", width=28):
    print(ch * width)


def show_error(message):
    print(f"Error: {message}")


def print_title(n):
    print_line()
    print(f"  MULTIPLICATION TABLE: {n}")
    print_line()


def print_table(n, up_to=10):
    print_title(n)

    for i in range(1, up_to + 1):
        print(f"{n:>3} x {i:>2} = {n * i:>4}")

    print_line("-")


def main():
    n = int(input("Enter a number: "))

    if n <= 0:
        show_error("please enter a positive number.")
        return

    up_to = int(input("Up to (0 = default of 10): "))

    if up_to == 0:
        print_table(n)
    else:
        print_table(n, up_to)


if __name__ == "__main__":
    main()