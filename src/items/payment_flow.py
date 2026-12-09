from src.database import get_payment

class payment_flow:
    def __init__(self, payment_id_list: list):
        self.flow = []
        for payment_id in payment_id_list:
            self.flow.append(get_payment(payment_id))
            

        


    