from inventory import Inventory

SAMPLE = [
    "Milk,MLK001,1.25,12",
    "Bread,BRD002,0.90,3",
    "Eggs,EGG003,2.40,30",
    "Coffee,COF004,7.50,2",
]


def print_report(inventory):
    print("=== MiniMart Inventory Report ===")
    for product in inventory.products():
        print(
            f"{product.name:<10} {product.sku:<8} "
            f"{product.price:>6.2f} x {product.quantity:>3} "
            f"= {product.line_value:>7.2f}"
        )
    print("-" * 40)
    print(f"Total inventory value: {inventory.total_value():.2f}")


def print_low_stock(inventory):
    print("\nLow-stock items:")
    for product in inventory.low_stock():
        print(f"- {product.name} ({product.sku}): {product.quantity} left")


def main():
    inventory = Inventory.from_lines(SAMPLE)
    print_report(inventory)
    print_low_stock(inventory)


if __name__ == "__main__":
    main()