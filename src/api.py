from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
from src.database import (
    init_db,
    get_all_payments, get_payment, add_payment, delete_payment,
    get_all_deposits,
    get_all_withdrawals
)
from datetime import date

class PaymentCreate(BaseModel):
    type : Literal["deposit", "withdrawal"]
    amount : float
    time : date 
    description : str | None = None

app = FastAPI()

init_db()




#Payments

@app.get("/payments")
def read_all_payment():
    payments = get_all_payments()
    return {"payments" : payments}

@app.get("/payments/deposits")
def read_all_deposits():
    deposits = get_all_deposits()
    return {"deposits" : deposits}

@app.get("/payments/withdrawals")
def read_all_withdrawals():
    withdrawals = get_all_withdrawals()
    return {"withdrawals" : withdrawals}

@app.get("/payments/{payment_id}")
def read_payment(payment_id: int):
    payment = get_payment(payment_id)
    if payment is None:
        raise HTTPException(status_code=404, detail=f"Payment with id {payment_id} not found")
    return {"payment": payment}

@app.post("/payments")
def create_payment(payment: PaymentCreate):
    add_payment(payment.type, payment.amount, payment.time, payment.description)
    return {"message" : f"Payment of type: {payment.type} from {payment.time} with amount: {payment.amount} got saved!"}

@app.delete("/payments/{payment_id}")
def remove_payment(payment_id: int):
    deleted = delete_payment(payment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Payment with id {payment_id} not found")
    return {"message": f"Payment with id {payment_id} got removed!"}