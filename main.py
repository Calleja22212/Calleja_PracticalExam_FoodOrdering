#Calleja, Aiden
#9 - Neon


from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, customer_name, food_item, quantity, unit_price):
        self.__customer_name = str(customer_name)
        
        self.__food_item = str(food_item)
        
        self.__quantity = int(quantity)
        
        self.__unit_price = float(unit_price)


    def get_customer_name(self):
        return self.__customer_name

    def get_food_item(self):
        return self.__food_item

    def get_quantity(self):
        return self.__quantity

    def get_unit_price(self):
        return self.__unit_price

    def get_total_amount(self):
        return  self.__unit_price * self.__quantity
        
    def display_order(self):
        print (f"""Customer Name: {self.__customer_name}
Food Item: {self.__food_item}
Quantity: {self.__quantity}
Unit Price: PHP {self.__unit_price}
Total Amount: PHP {self.__unit_price * self.__quantity}""")

    @abstractmethod   
    def process_payment(self):
        pass


class CashPayment (Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, cash_received):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.cash_received = float(cash_received)
    
    def process_payment(self):
        print(f"""Payment Method: Cash

Payment Details
Cash Received: {self.cash_received}""")
        if float(self.get_unit_price() * self.get_quantity()) < self.cash_received:
            change = self.cash_received - float(self.get_unit_price() * self.get_quantity())
            print("Change: ", change)
    
class GCashPayment (Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, reference_number):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.reference_number = str(reference_number)

    def process_payment(self):
        print(f"""Payment Method: GCash

Payment Details
Reference Number: {self.reference_number}""")
        
class CardPayment (Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, card_type):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.card_type = str(card_type)

    def process_payment(self):
        print(f"""Payment Method: Card

Payment Details
Card Type: {self.card_type}""")

item = {1:"Chicken Burger", 2:"Pepperoni Pizza", 3:"Carbonara"}
price = {"Chicken Burger":120, "Pepperoni Pizza":250, "Carbonara":180}


def validate_item(x):
    while x not in [1, 2, 3]:
        print("Item not found in menu. Try again.")
        x = int(input("Select food item (1-3): "))
    return x

def validate_quantity(x):
    while x <= 0:
        print("Invalid quantity value. Try again.")
        x = int(input("Enter quantity: "))
    return x


print("-" * 30)
print("FOOD ORDERING AND PAYMENT SYSTEM")
print("-" * 30)

print("""
========FOOD MENU========
1. Chicken Burger - PHP 120
2. Pepperoni Pizza - PHP 250
3. Carbonara - PHP 180
=========================""")

print("""
--- CASH ORDER ---""")
n1 = input("Enter customer name: ")
c1 = int(input("Select food item (1-3): "))
c1 = validate_item(c1)
q1 = int(input("Enter quantity: "))
q1 = validate_quantity(q1)
print(f"Total Payment: PHP {price[item[c1]] * q1:.2f}")

rec = float(input("Enter cash received: "))
while rec < price[item[c1]] * q1:
    print("Payment must be equal to or more than total. Try again.")
    rec = float(input("Enter cash received: "))

print("""
--- GCASH ORDER ---""")
n2 = input("Enter customer name: ")
c2 = int(input("Select food item (1-3): "))
c2 = validate_item(c2)
q2 = int(input("Enter quantity: "))
q2 = validate_quantity(q2)
print(f"Total Payment: PHP {price[item[c2]] * q2:.2f}")
ref_num = input("Enter GCash reference number: ")

print("""
--- CARD ORDER ---""")
n3 = input("Enter customer name: ")
c3 = int(input("Select food item (1-3): "))
c3 = validate_item(c3)
q3 = int(input("Enter quantity: "))
q3 = validate_quantity(q3)
print(f"Total Payment: PHP {price[item[c3]] * q3:.2f}")

card = input("Enter card type (Visa/Mastercard): ").title()
while card not in ["Visa", "Mastercard"]:
    print("Enter a valid card (Visa/Mastercard). Try again.")
    card = input("Enter card type (Visa/Mastercard): ").title()

cashpay = CashPayment(n1, item[c1], q1, price[item[c1]], rec)
gcashpay = GCashPayment(n2, item[c2], q2, price[item[c2]], ref_num)
cardpay = CardPayment(n3, item[c3], q3, price[item[c3]], card)

print("-" * 30)
print("     ORDER SUMMARY     ")
print("-" * 30)

orders = [cashpay, gcashpay, cardpay]
for i in orders:
     i.display_order()
     i.process_payment()
     print("""Payment successful!
""")
     print("-" * 30)



        
