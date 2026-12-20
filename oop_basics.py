# class Transaction:
#     pass
# t1 = Transaction()
# t2 = Transaction()
# t3 = Transaction()

# t1.id = 101
# t1.amount = 5000
# t1.country = 'Canada'

# t2.id = 102
# t2.amount = 15000
# t2.country = 'India'

# t3.id = 103
# t3.amount = 25000
# t3.country = 'UAE'

# print(t1.amount+t2.amount+t3.amount)



class Transaction:
    risk_threshold = 20000
    def __init__(self,id,amount,country):
        self.id = id
        self.amount = amount
        self.country = country
    def assign_risk(self):
        if self.amount >= self.risk_threshold:
            return "HIGH"
        else:
            return "LOW"
class InternationalTransaction(Transaction):
    pass
class DomesticTransaction(Transaction):
    pass
t1 = Transaction(101,5000,"Canada")
t2 = Transaction(102,15000,"India")
t3 = Transaction(103,25000,"UAE")
t4 = InternationalTransaction(104, 35000, "USA")
t5 = DomesticTransaction(105, 8000, "Canada")
print(t4.amount)
print(t4.assign_risk())
t1.risk=t1.assign_risk()
t2.risk=t2.assign_risk()
t3.risk=t3.assign_risk()
t4.risk=t4.assign_risk()
t5.risk=t5.assign_risk()
print(t1.amount+t2.amount+t3.amount)
print(t1.risk,t2.risk,t3.risk)
print(t4.amount, t5.amount)
print(t4.risk, t5.risk)






