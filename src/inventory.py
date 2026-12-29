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
    items.append({"id": max((item["id"] for item in items), default=0) + 1,
                  "name": name, "quantity": quantity,
                  "reorder_level": reorder_level, "unit_price": unit_price})
    save_inventory(items)


def low_stock_items():
    return [item for item in load_inventory() if item["quantity"] <= item["reorder_level"]]


def print_inventory():
    items = load_inventory()
    if not items:
        print("Inventory is empty. Add an item to get started.")
        return
    print(f"{'ID':<4}{'ITEM':<24}{'QTY':>8}{'REORDER':>10}{'VALUE':>12}")
    for item in items:
        value = item["quantity"] * item["unit_price"]
        flag = " LOW" if item["quantity"] <= item["reorder_level"] else ""
        print(f"{item['id']:<4}{item['name']:<24}{item['quantity']:>8}{item['reorder_level']:>10}{value:>12.2f}{flag}")


def main():
    while True:
        print("\nStocksmart | Inventory Manager")
        print("1. View inventory  2. Add item  3. Low-stock report  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print_inventory()
        elif choice == "2":
            try:
                name = input("Item name: ").strip()
                quantity = int(input("Quantity: "))
                reorder = int(input("Reorder level: "))
                price = float(input("Unit price: "))
                if not name or min(quantity, reorder, price) < 0:
                    raise ValueError
                add_item(name, quantity, reorder, price)
                print("Item saved.")
            except ValueError:
                print("Enter a name and valid non-negative numbers.")
        elif choice == "3":
            alerts = low_stock_items()
            print("Low stock: " + (", ".join(item["name"] for item in alerts) if alerts else "none"))
        elif choice == "4":
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
