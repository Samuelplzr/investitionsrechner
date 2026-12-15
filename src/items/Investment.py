from src.items.payment_flow import PaymentFlow
from src.methods.net_present_value_method import calculate_npv, interpret_npv


class Investment:
    def __init__(self, name: str, payment_flow: PaymentFlow, interest_rate: float):
        self.name = name
        self.payment_flow = payment_flow
        self.interest_rate = interest_rate

    def get_net_present_value(self) -> float:
        return calculate_npv(self.payment_flow, self.interest_rate)

    def evaluate_npv(self) -> str:
        npv = self.get_net_present_value()
        return interpret_npv(npv)

    def is_worth_it(self) -> bool:
        if self.get_net_present_value() > 0:
            return True
        else:
            return False