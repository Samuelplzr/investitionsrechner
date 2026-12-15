from src.database import init_db
from src.items.payment import Payment
from src.items.payment_flow import PaymentFlow
from src.items.investment import Investment


def main():
    init_db()

    # Beispiel: Maschine kostet 10.000 € in Jahr 0 (2026) und bringt Überschüsse in 2027, 2028, 2029
    p0 = Payment("withdrawal", 10000, "2026-01-01", "Anschaffung Maschine (AZ0)")
    p1 = Payment("deposit", 4000, "2027-01-01", "Einzahlung Jahr 1")
    p2 = Payment("deposit", 4500, "2028-01-01", "Einzahlung Jahr 2")
    p3 = Payment("deposit", 4000, "2029-01-01", "Einzahlung Jahr 3")

    flow = PaymentFlow([p0, p1, p2, p3])
    maschine = Investment(name="Produktionsmaschine A", payment_flow=flow, interest_rate=0.06)

    print(f"Investition: {maschine.name}")
    print(maschine.evaluate_npv())
    print(f"Lohnt sich die Investition? {maschine.is_worth_it()}")


if __name__ == "__main__":
    main()