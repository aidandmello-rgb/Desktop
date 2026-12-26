class computer:
    def __init__(self):
        self.__maxprice = 900
    def set(self):
        print("Selling Price", self.__maxprice)
    def setmaxprice(self, price):
        self.__maxprice = price

c = computer()
c.set()
c.setmaxprice(1000)
c.set()