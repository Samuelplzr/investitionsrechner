from src.items.payment import Payment

from src.items.payment_flow import PaymentFlow

from src.database import (
    get_connection,
    init_db,
    add_payment,
    delete_payment,
    get_payment,
    get_all_payments
)


def main():
    init_db()

    payment_objects = []
    for row in get_all_payments():
        payment = Payment(
            type=row["type"],
            amount=row["amount"],
            time=row["time"],
            description=row["description"],
        )
        payment_objects.append(payment)

    payment_flow = PaymentFlow(payment_objects)

    print("Unsortiert:")
    print(payment_flow)

    sorted_payments = payment_flow.merge_sort_datetime()
    print("Sortiert:")
    for p in sorted_payments:
        print(p)


    



if __name__ == "__main__":
    main()