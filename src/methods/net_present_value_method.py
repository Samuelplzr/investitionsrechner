from src.items.payment_flow import PaymentFlow


class NetPresentValueMethod:
    """Calculates and evaluates the Net Present Value (NPV) of an investment by discounting all net cash flows to the present."""

    def calculate(self, payment_flow: PaymentFlow, interest_rate: float) -> float:
        if interest_rate <= -1:
            raise ValueError("Interest rate must be greater than -1.")

        yearly_cashflows = payment_flow.get_yearly_net_cashflows()
        if len(yearly_cashflows) == 0:
            return 0.0

        npv = 0.0
        for year, net_cashflow in yearly_cashflows.items():
            present_value = net_cashflow / ((1 + interest_rate) ** year)
            npv = npv + present_value

        return round(npv, 2)

    def interpret(self, npv: float) -> str:
        if npv > 0:
            return f"NPV = {npv} EUR (> 0): The investment is profitable."
        elif npv == 0:
            return f"NPV = {npv} EUR (= 0): The investment is neutral."
        else:
            return f"NPV = {npv} EUR (< 0): The investment is not profitable."