class employee:
    def __init__(self):
        print("employee created")

    def __del__ (self):
        print("destructor called")

def create_obj():
    print("print making the object")
    obj=employee()
    print("function closed")
    return obj

print("calling the obj funtion")
obj=create_obj()
print("program ends")