class Cost:
    def __init__(self, total_fees):
        self.total_fees = total_fees
        self.paid_fees = 0
        
    def pay_fees(self, amount):
        if self.total_fees == self.paid_fees:
            print("NO Due FEES")
        elif amount > 0 and amount <= self.total_fees:
            self.paid_fees += amount
        else:
            print("NO VALID AMOUNT")
        

   
    def due_fees(self):
        due = self.total_fees - self.paid_fees
        return due
    
    def display_details(self):
        print("Total Fees: ", self.total_fees)
        print("Fees Paid: ", self.paid_fees)
        print("Due Fees: ", self.due_fees())

    def get_total_fees(self):
        return self.total_fees

    def add_fees(self, amount):
        self.total_fees += amount

    def add_salary(self,amount):
        self.total_fees += amount
        
        
