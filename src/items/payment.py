from datetime import date
from src.database import add_payment, delete_payment


class Payment:
    def __init__(self, type: str, amount: float, time: date | str, description: str, payment_id: int | None = None):
        if type != "deposit" and type != "withdrawal":
            raise ValueError("The payment type can only be 'deposit' or 'withdrawal'!")
        else:
            self.type = type

        if amount <= 0:
            raise ValueError("Amount must be greater than 0!")
        else:
            self.amount = float(amount)

        if isinstance(time, date):
            self.time = time
        elif isinstance(time, str):
            self.time = date.fromisoformat(time)
        else:
            raise TypeError("time must be a date object or a string in format 'YYYY-MM-DD'!")

        self.description = description
        self.id = payment_id

    def __str__(self):
        return f"""Payment-Info:
            id: {self.id} |
            type: {self.type} |
            amount: {self.amount} |
            time: {self.time} |
            description: {self.description} |"""

    def save(self):
        self.id = add_payment(self.type, self.amount, self.time, self.description)

    def delete(self):
        if self.id is not None:
            delete_payment(self.id)
            self.id = None