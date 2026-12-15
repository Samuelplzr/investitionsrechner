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

    def __str__(self):
        output = ""
        for payment in self.payment_list:
            output = output + f"{payment}\n---------------------------------------------------------------------\n"
        return output

    def add_payment_to_flow(self, payment: Payment):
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

    def merge_sort_datetime(self, payments: list[Payment] | None = None) -> list[Payment]:
        if payments is None:
            payments = self.payment_list

        if len(payments) <= 1:
            return payments

        mitte = len(payments) // 2
        links = self.merge_sort_datetime(payments[:mitte])
        rechts = self.merge_sort_datetime(payments[mitte:])

        return self.merge_datetime(links, rechts)

    @staticmethod
    def merge_datetime(links, rechts):
        sorted_payment_list = []
        i = j = 0

        while i < len(links) and j < len(rechts):
            if links[i].time <= rechts[j].time:
                sorted_payment_list.append(links[i])
                i += 1
            else:
                sorted_payment_list.append(rechts[j])
                j += 1

        sorted_payment_list.extend(links[i:])
        sorted_payment_list.extend(rechts[j:])

        return sorted_payment_list

    def get_yearly_net_cashflows(self) -> dict[int, float]:
        sorted_payments = self.merge_sort_datetime()
        if len(sorted_payments) == 0:
            return {}

        base_year = sorted_payments[0].time.year
        yearly_cashflows = {}

        for payment in sorted_payments:
            j = payment.time.year - base_year
            if j not in yearly_cashflows:
                yearly_cashflows[j] = 0.0

            if payment.type == "deposit":
                yearly_cashflows[j] = yearly_cashflows[j] + payment.amount
            else:
                yearly_cashflows[j] = yearly_cashflows[j] - payment.amount

        return yearly_cashflows