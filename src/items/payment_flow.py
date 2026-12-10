from src.items.payment import Payment


class PaymentFlow:
    def __init__(self, payment_list: list | None = None):
        if payment_list is None:
            self.payment_list = []
        else:
            self.payment_list = list(payment_list)

        self.deposit_list = []
        self.withdrawal_list = []
        self.divide_payment_list()

    def add_payment(self, payment: Payment):
        self.payment_list.append(payment)
        if payment.type == "deposit":
            self.deposit_list.append(payment)
        else:
            self.withdrawal_list.append(payment)

    def divide_payment_list(self):
        self.deposit_list = []
        self.withdrawal_list = []

        for payment in self.payment_list:
            if payment.type == "deposit":
                self.deposit_list.append(payment)
            else:
                self.withdrawal_list.append(payment)