from abc import ABC, abstractmethod

class AbstractClass(ABC):
    def print(self, x):
        print("passed value:", x)
    @abstractmethod
    def task(self):
        print("we are inside abstract class")
class test_class(AbstractClass):
    def task(self):
        print("we are inside the test class")
test_obj = test_class()
test_obj.task()
test_obj.print(100)