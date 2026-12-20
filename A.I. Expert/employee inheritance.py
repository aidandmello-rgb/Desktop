class person:
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber=idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
class employee(person):
    def __init__(self, name, idnumber, salary, position):
        self.salary=salary
        self.position=position
        person.__init__(self, name, idnumber)
a = employee("John", 8585, 10000, "intern")
a.display()

        