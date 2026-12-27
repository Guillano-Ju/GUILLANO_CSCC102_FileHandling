# Lab 1.3: Shape Drawer

# Function 1: Print a row
def print_row(ch="*", count=5):
    print(ch * count)


# Function 2: Draw a rectangle
def draw_rectangle(rows, cols, ch="#"):
    for i in range(rows):
        print_row(ch, cols)


# Function 3: Draw a triangle
def draw_triangle(height, ch="*"):
    for i in range(1, height + 1):
        print_row(ch, i)


# Function 4: Draw a hollow square
def draw_hollow_square(size, ch="o"):
    print_row(ch, size)

    for i in range(size - 2):
        print(ch + " " * (size - 2) + ch)

    print_row(ch, size)


# Main Program
def main():

    print("print_row()")
    print_row()
    print()

    print('print_row("-", 12)')
    print_row("-", 12)
    print()

    print("draw_rectangle(3, 8)")
    draw_rectangle(3, 8)
    print()

    print("draw_triangle(4)")
    draw_triangle(4)
    print()

    print('draw_triangle(3, "+")')
    draw_triangle(3, "+")
    print()

    print("draw_hollow_square(5)")
    draw_hollow_square(5)
    print()


if __name__ == "__main__":
    main()