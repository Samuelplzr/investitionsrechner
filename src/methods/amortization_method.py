from src.items.payment_flow import PaymentFlow


class AmortizationMethod:
    """Calculates and evaluates the dynamic payback period by tracking when the cumulative discounted cash flow turns positive."""

    def calculate(self, payment_flow: PaymentFlow, interest_rate: float) -> dict:
        if interest_rate <= -1:
            raise ValueError("Interest rate must be greater than -1.")

        yearly_cashflows = payment_flow.get_yearly_net_cashflows()
        if len(yearly_cashflows) == 0:
            return {
                "amortization_year": None,
                "is_amortized": False,
                "yearly_npv_history": {}
            }

        cumulative_npv = 0.0
        amortization_year = None
        yearly_npv_history = {}

        for year in sorted(yearly_cashflows.keys()):
            net_cashflow = yearly_cashflows[year]
            present_value = net_cashflow / ((1 + interest_rate) ** year)
            cumulative_npv = cumulative_npv + present_value
            yearly_npv_history[year] = round(cumulative_npv, 2)

            if amortization_year is None and cumulative_npv > 0:
                amortization_year = year

        if amortization_year is not None:
            is_amortized = True
        else:
            is_amortized = False

        return {
            "amortization_year": amortization_year,
            "is_amortized": is_amortized,
            "yearly_npv_history": yearly_npv_history
        }

    def interpret(self, amortization_result: dict, total_years: int) -> str:
        if not amortization_result["is_amortized"]:
            return "The investment does not pay back within the useful life."

        year = amortization_result["amortization_year"]
        if year < total_years:
            return f"Payback reached in year {year} (before the end of the {total_years}-year useful life): Lower risk."
        else:
            return f"Payback reached in year {year} (at the end of the useful life): Minimum duration required."