class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed= max_speed
        self.mileage = mileage
class bus(vehicle):
    pass

child = bus('Volvo', 180, 12)
print("The name of the bus is", child.name, "The maximum speed of the bus is", child.max_speed, "The mileage of the bus is", child.mileage)
