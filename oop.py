class Dog():
    legs = 4  #class variables
    def __init__(self,name,color,age):
        self.name = name  #instanse variables
        self.color = color
        self.age = age

    def sit(self):
        print(f" {self.name} is sitting now!")

    def stand(self):
        print(f"{self.name} is standing now!")

    def rollover(self):
        print(f"{self.name} is rolling over now!")

dog_1 = Dog("Jack","black",8)

print(dog_1.name)
print(dog_1.color)
print(dog_1.age)

dog_1.sit()
dog_1.stand()
dog_1.rollover()

class Car():
    wheels = 2
    def __init__(self,company,year,color):
        self.company = company
        self.year = year
        self.color = color

    def start(self):
        print(f"The {self.company} is now started!")

    def stop(self):
        print(f"The {self.company} is stoped")

car_1 = Car("Honda",2021,"black")
car_2 = Car("Hero",2022,"blue")

car_1.start()
car_2.stop()
print(Car.wheels)


#super function

class Rectangle():
    def __init__(self,height,width):
        self.height = height
        self.width = width

class Square(Rectangle):
    def __init__(self,height,width):
        super().__init__(height,width)

    def area(self):
        return self.height*self.width

class Cube(Rectangle):
    def __init__(self,height,width,length):
        super().__init__(height, width)
        self.length = length

    def volume(self):
        return self.height*self.width*self.length


square = Square(3,3)
cube = Cube(3,3,3)

print(square.area())
print(cube.volume())

