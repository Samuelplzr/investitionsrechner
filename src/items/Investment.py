from src.items.payment_flow import PaymentFlow
from src.methods.net_present_value_method import NetPresentValueMethod
from src.methods.amortization_method import AmortizationMethod
from src.methods.internal_rate_of_return_method import InternalRateOfReturnMethod


class Investment:
    """Represents an investment and evaluates its payment flow using dynamic investment appraisal methods."""

    def __init__(self, name: str, payment_flow: PaymentFlow, interest_rate: float):
        self.name = name
        self.payment_flow = payment_flow
        self.interest_rate = interest_rate
        self.npv_method = NetPresentValueMethod()
        self.amortization_method = AmortizationMethod()
        self.irr_method = InternalRateOfReturnMethod()

    def get_net_present_value(self) -> float:
        return self.npv_method.calculate(self.payment_flow, self.interest_rate)

    def evaluate_npv(self) -> str:
        npv = self.get_net_present_value()
        return self.npv_method.interpret(npv)

    def get_amortization(self) -> dict:
        return self.amortization_method.calculate(self.payment_flow, self.interest_rate)

    def evaluate_amortization(self) -> str:
        result = self.get_amortization()
        yearly_cashflows = self.payment_flow.get_yearly_net_cashflows()
        if len(yearly_cashflows) == 0:
            total_years = 0
        else:
            total_years = max(yearly_cashflows.keys())
        return self.amortization_method.interpret(result, total_years)

    def get_internal_rate_of_return(self) -> float | None:
        return self.irr_method.calculate(self.payment_flow)

    def evaluate_irr(self) -> str:
        irr = self.get_internal_rate_of_return()
        return self.irr_method.interpret(irr, self.interest_rate)

    def is_worth_it(self) -> bool:
        if self.get_net_present_value() > 0:
            return True
        else:
            return False

    def full_report(self) -> str:
        return (
            f"=== Investment Report: {self.name} ===\n"
            f"1. NPV:          {self.evaluate_npv()}\n"
            f"2. Amortization: {self.evaluate_amortization()}\n"
            f"3. IRR:          {self.evaluate_irr()}"
        )