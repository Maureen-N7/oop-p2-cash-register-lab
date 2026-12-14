#!/usr/bin/env python3


class CashRegister:

    def __init__(self, discount=0):
        # Store the discount
        self.discount = discount

        # Start the total at zero
        self.total = 0

        # Create an empty list for purchased items
        self.items = []

        # Create an empty list for previous transactions
        self.previous_transactions = []

    def add_item(self, title, price, quantity=1):
        self.total += price * quantity

        for _ in range(quantity):
            self.items.append(title)

        self.previous_transactions.append({
        "item": title,
        "price": price,
        "quantity": quantity
    })
    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            self.total = self.total - (self.total * self.discount / 100)
            print(f"After the discount, the total comes to ${self.total:g}.")
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
        else:
            transaction = self.previous_transactions.pop()

        self.total -= transaction["price"] * transaction["quantity"]

        for _ in range(transaction["quantity"]):
            self.items.remove(transaction["item"])        