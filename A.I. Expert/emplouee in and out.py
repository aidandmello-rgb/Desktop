class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called")
def create_obj():
    print("Making object...")
    obj = Employee()
    print("function end...")
    return obj
print("Calling Create_obj() function...")
objectcreated = create_obj()
print("program end...")