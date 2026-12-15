from src.items.payment_flow import PaymentFlow

"""Calculates the Net Present Value (NPV) by discounting each period's net cash flow (inflows minus outflows) 
to its present value using a given discount rate and summing them up. An NPV greater than zero indicates a financially 
viable investment."""
def calculate_npv(payment_flow: PaymentFlow, interest_rate: float) -> float:

    if interest_rate <= -1:
        raise ValueError("Interest rate must be greater than -1 (e.g. 0.06 for 6%).")

    yearly_cashflows = payment_flow.get_yearly_net_cashflows()
    if len(yearly_cashflows) == 0:
        return 0.0

    capital_value = 0.0

    for j, net_cashflow in yearly_cashflows.items():
        present_value = net_cashflow / ((1 + interest_rate) ** j)
        capital_value = capital_value + present_value

    return round(capital_value, 2)


def interpret_npv(npv: float) -> str:

    if npv > 0:
        return f"Kapitalwert = {npv} € (> 0): Die Investition ist vorteilhaft (besser als Kapitalmarktanlage)."
    elif npv == 0:
        return f"Kapitalwert = {npv} € (= 0): Die Investition ist neutral (Verzinsung entspricht exakt dem Kalkulationszinssatz)."
    else:
        return f"Kapitalwert = {npv} € (< 0): Die Investition ist unvorteilhaft (Anschaffungsauszahlung wird nicht gedeckt)."