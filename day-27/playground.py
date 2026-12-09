def add(*args):
    add_num = 0
    print(args, type(args))
    for arg in args:
        add_num += arg
    return add_num

# print(add(1,2,3,4,5,6,7,8,9,10))

def calculate(n, **kwargs):
    print(kwargs, type(kwargs))
    # for key, value in kwargs.items():
    #     print(key, value)
    n += kwargs["add"]
    n *= kwargs["multiply"]
    print(n)

calculate(2, add=3, multiply=5)

class Car:
    def __init__(self, **kw):
        self.make = kw.get("make")
        self.model = kw.get("model")
        self.color = kw.get("color")

my_car = Car(make="Ford")
print(my_car.make)
print(my_car.model)
print(my_car.color)
