# Lab 1.4: Greeting Counter

greet_count = 0


def greet(name, greeting="Good morning"):
    global greet_count

    print(f"{greeting}, {name}!")
    greet_count += 1


def show_greet_count():
    print(f"Greetings given: {greet_count}")


def main():
    greet("Ana")
    greet("Ben", "Magandang hapon")

    user_name = input("Enter your name: ")
    greet(user_name)

    friend_name = input("Enter a friend's name: ")
    greet(friend_name, "Welcome to NDMU")

    print()
    show_greet_count()


if __name__ == "__main__":
    main()