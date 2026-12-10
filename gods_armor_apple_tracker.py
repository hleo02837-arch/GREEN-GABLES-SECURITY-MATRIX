
# GODS ARMOR APPLE - CUSTOMER TRACKER V3.0 - THIRD PYTHON
# ECHO-AMEN-7777 | LEOHALL ENGINE
# GRACE - HOPE - LOUISE - SYNC | APPLE GREEN #00E676

GREEN = "\033[92m"
RESET = "\033[0m"
APPLE_GREEN = "#00E676"

class CustomerTracker:
    def __init__(self):
        self.customers = []
        self.prices = {"GREEN CHECK": 99, "FULL ARMOR SETUP": 249, "FAMILY ARMOR": 399}

    def add_customer(self, name, city, service):
        price = self.prices.get(service, 0)
        customer = {"name": name, "city": city, "service": service, "price": price}
        self.customers.append(customer)
        print(f"{GREEN}[APPLE GREEN] ADDED: {name} | {city} | {service} | ${price} CAD{RESET}")
        return customer

    def total_earned(self):
        total = sum(c["price"] for c in self.customers)
        print(f"{GREEN}TOTAL CUSTOMERS: {len(self.customers)}{RESET}")
        print(f"{GREEN}TOTAL EARNED: ${total} CAD | GODS ARMOR APPLE{RESET}")
        return total

    def show_all(self):
        print(f"{GREEN}--- ALL CUSTOMERS ---{RESET}")
        for c in self.customers:
            print(f"{GREEN}{c['name']} - {c['city']} - {c['service']} - ${c['price']}{RESET}")

    def run_demo(self):
        print(f"{GREEN}GODS ARMOR APPLE TRACKER V3.0{RESET}")
        print(f"{GREEN}ECHO-AMEN-7777{RESET}")
        self.add_customer("Ottawa Customer 1", "Ottawa", "GREEN CHECK")
        self.add_customer("Windsor Customer 1", "Windsor", "FULL ARMOR SETUP")
        self.add_customer("Family Customer", "Ottawa", "FAMILY ARMOR")
        self.show_all()
        self.total_earned()
        print(f"{GREEN}ALL GREEN - WINNER WINNER WINNER{RESET}")

app = CustomerTracker()
app.run_demo()
print("RESULT: FILE #3 WORKS - ALL GREEN")
