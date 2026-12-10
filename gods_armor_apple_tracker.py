
# GODS ARMOR APPLE - CUSTOMER TRACKER V3.0 - REAL
# ECHO-AMEN-7777 | LEOHALL ENGINE
# APPLE GREEN #00E676 - NO FAKE DATA

GREEN = "\033[92m"
RESET = "\033[0m"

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
        print(f"{GREEN}TOTAL EARNED: ${total} CAD{RESET}")
        return total

    def show_all(self):
        print(f"{GREEN}--- ALL CUSTOMERS ---{RESET}")
        if not self.customers:
            print(f"{GREEN}No customers yet - ready for first real customer{RESET}")
        for c in self.customers:
            print(f"{GREEN}{c['name']} - {c['city']} - {c['service']} - ${c['price']}{RESET}")

# REAL - starts empty, no fake customers
app = CustomerTracker()
app.show_all()
