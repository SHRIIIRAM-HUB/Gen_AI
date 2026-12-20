from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing Credit Card payment of Rs.{amount}")


class UPIPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing UPI payment of Rs.{amount}")


payments = [
    CreditCardPayment(),
    UPIPayment(),
]

for method in payments:
    method.process_payment(1499)