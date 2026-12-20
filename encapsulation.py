class Transaction:
    risk_threshold = 10000
    def __init__(self,id,country,amount):
        self.id = id
        self.country=country
        self.__amount=amount
    def get_amount(self):
        return self.__amount
    def set_amount(self,amount):
        if amount>0:
            self.__amount = amount
        else:
            print("Invalid amount")
    def assign_risk(self):
        if self.__amount>=self.risk_threshold:
            return "HIGH"
        else:
            return "LOW"
t1 = Transaction(101,"Canada",5000)
print(t1.get_amount())
print(t1.assign_risk())
t1.set_amount(15000)
print(t1.get_amount())
print(t1.assign_risk())
t1.set_amount(-2000)
print(t1.get_amount())
print(t1.assign_risk())
        
