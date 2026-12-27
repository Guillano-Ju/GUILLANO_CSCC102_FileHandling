# LAB 1.2: CANTEEN RECEIPT

def print_line(ch="-", width=40):
    print(ch * width)


def print_header(store_name, date):
    print_line("=")
    print(f"{store_name:^40}")
    print(f"{date:^40}")
    print_line("=")
    print(f"{'Item':<16}{'Qty':>4}{'Price':>9}{'Amount':>11}")
    print_line()


def print_item(item, qty, price):
    amount = qty * price
    print(f"{item:<16}{qty:>4}{price:>9.2f}{amount:>11.2f}")


def print_total(total, cash):
    change = cash - total
    print_line()
    print(f"{'TOTAL':<20}{total:>20.2f}")
    print(f"{'CASH':<20}{cash:>20.2f}")
    print(f"{'CHANGE':<20}{change:>20.2f}")
    print_line("=")


def main():
    cash = float(input("Enter cash amount: "))

    total = (2 * 15) + (1 * 65) + (1 * 45) + (2 * 20)

    print_header("NDMU CANTEEN", "December 27, 2026")
    print_item("Rice", 2, 15)
    print_item("Chicken Adobo", 1, 65)
    print_item("Pancit Canton", 1, 45)
    print_item("Iced Tea", 2, 20)
    print_total(total, cash)


if __name__ == "__main__":
    main()