from src.items.payment_flow import PaymentFlow
from src.methods.net_present_value_method import NetPresentValueMethod


class InternalRateOfReturnMethod:
    """Calculates and evaluates the Internal Rate of Return (IRR) where the Net Present Value equals zero."""

    def calculate(self, payment_flow: PaymentFlow, tolerance: float = 1e-6, max_iterations: int = 1000) -> float | None:
        yearly_cashflows = payment_flow.get_yearly_net_cashflows()
        if len(yearly_cashflows) == 0:
            return None

        has_positive = False
        has_negative = False
        for cashflow in yearly_cashflows.values():
            if cashflow > 0:
                has_positive = True
            elif cashflow < 0:
                has_negative = True

        if not has_positive or not has_negative:
            return None

        npv_method = NetPresentValueMethod()
        low = -0.99
        high = 10.0

        npv_low = npv_method.calculate(payment_flow, low)
        npv_high = npv_method.calculate(payment_flow, high)

        if npv_low * npv_high > 0:
            return None

        for _ in range(max_iterations):
            mid = (low + high) / 2
            npv_mid = npv_method.calculate(payment_flow, mid)

            if abs(npv_mid) <= tolerance:
                return round(mid, 4)

            if npv_low * npv_mid < 0:
                high = mid
                npv_high = npv_mid
            else:
                low = mid
                npv_low = npv_mid

        return round((low + high) / 2, 4)

    def interpret(self, irr: float | None, interest_rate: float) -> str:
        if irr is None:
            return "No unique IRR could be determined."

        irr_percent = round(irr * 100, 2)
        rate_percent = round(interest_rate * 100, 2)

        if irr > interest_rate:
            return f"IRR = {irr_percent}% (> discount rate {rate_percent}%): The investment is profitable."
        elif irr == interest_rate:
            return f"IRR = {irr_percent}% (= discount rate {rate_percent}%): The investment is neutral."
        else:
            return f"IRR = {irr_percent}% (< discount rate {rate_percent}%): The investment is not profitable."