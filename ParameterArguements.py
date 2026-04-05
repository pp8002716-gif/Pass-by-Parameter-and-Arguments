class BookMyShow:
    def makePayment(self,paymentType):                 # paymentType ---> Parameter
        print(paymentType, "Payment is succesfull")     

b = BookMyShow()
b.makePayment("UPI")                                   #  UPI, CreditCard, cash ---->   Arguments
b.makePayment("CreditCard")                            #  Actual values
b.makePayment("Cash")