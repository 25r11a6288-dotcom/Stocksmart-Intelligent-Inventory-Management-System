import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "inventory.json"


def load_inventory():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_inventory(items):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


def add_item(name, quantity, reorder_level, unit_price):
    items = load_inventory()
    next_id = max((item["id"] for item in items), default=0) + 1
    items.append({
        "id": next_id,
        "name": name,
        "quantity": quantity,
        "reorder_level": reorder_level,
        "unit_price": unit_price,
    })
    save_inventory(items)


def show_inventory():
    items = load_inventory()
    if not items:
        print("Inventory is empty.")
        return

    print(f"{'ID':<5}{'ITEM':<24}{'QTY':>8}{'REORDER':>10}{'VALUE':>12}")
    for item in items:
        value = item["quantity"] * item["unit_price"]
        alert = " LOW STOCK" if item["quantity"] <= item["reorder_level"] else ""
        print(
            f"{item['id']:<5}{item['name']:<24}"
            f"{item['quantity']:>8}{item['reorder_level']:>10}"
            f"{value:>12.2f}{alert}"
        )


def show_low_stock():
    items = [
        item for item in load_inventory()
        if item["quantity"] <= item["reorder_level"]
    ]
    if not items:
        print("No low-stock items.")
        return

    print("Items to reorder:")
    for item in items:
        print(f"- {item['name']} (quantity: {item['quantity']})")


def main():
    while True:
        print("\nStocksmart Inventory Manager")
        print("1. View inventory")
        print("2. Add item")
        print("3. Low-stock report")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_inventory()
        elif choice == "2":
            try:
                name = input("Item name: ").strip()
                quantity = int(input("Quantity: "))
                reorder_level = int(input("Reorder level: "))
                unit_price = float(input("Unit price: "))

                if not name or quantity < 0 or reorder_level < 0 or unit_price < 0:
                    print("Enter a name and non-negative numbers.")
                    continue

                add_item(name, quantity, reorder_level, unit_price)
                print("Item added.")
            except ValueError:
                print("Enter valid numbers.")
        elif choice == "3":
            show_low_stock()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
