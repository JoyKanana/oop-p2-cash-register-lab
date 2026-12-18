#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, bool) or not isinstance(value, int):
            print("Not valid discount")
            self._discount = 0
        elif 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0

    def add_item(self, title, price, quantity=1):
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
            raise ValueError("quantity must be a positive integer")

        self.total += price * quantity
        self.items.extend([title] * quantity)
        self.previous_transactions.append({
            "item": title,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total *= (100 - self.discount) / 100
        if abs(self.total - round(self.total)) < 1e-9:
            self.total = round(self.total)

        if float(self.total).is_integer():
            display_total = str(int(self.total))
        else:
            display_total = str(round(self.total, 2)).rstrip("0").rstrip(".")
        print(f"After the discount, the total comes to ${display_total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()
        item = transaction["item"]
        price = transaction["price"]
        quantity = transaction["quantity"]

        self.total -= price * quantity
        if abs(self.total) < 1e-9:
            self.total = 0.0

        for _ in range(quantity):
            for index in range(len(self.items) - 1, -1, -1):
                if self.items[index] == item:
                    del self.items[index]
                    break
