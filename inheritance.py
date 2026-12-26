class Animal():

    alive = True

    def eat(self):
        print("This animal is eating")

    def sleep(self):
        print("This animal is sleeping")

class Rabbit(Animal):
    def __init__(self):
        self.name = "jack"
    def run(self):
        print(f"This {self.name} is running")

class Fish(Animal):
    def __init__(self):
        self.name = "joe"
    def swim(self):
        print(f"This {self.name} is swimming")

class Hawk(Animal):
    def __init__(self):
        self.name = "eve"
    def fly(self):
        print(f"This {self.name} is flying")

rabbit = Rabbit()
fish = Fish()
hawk = Hawk()

rabbit.run()
fish.swim()
hawk.fly()

#multilevel inheritances

class Organisms():
    alive = True

class Animal(Organisms):

    def eat(self):
        print("This animal is eating")

class Dog(Animal):

    def bark(self):
        print("This dog is barking")

dog = Dog()

print(dog.alive)


#multiple inheritance
class Animal():
    alive = True

class Prey(Animal):
    def flee(self):
        print(f"This animal flees")

class Hunt(Animal):
    def hunt(self):
        print(f"This animal hunts")


class Rabbit(Prey):
    def __init__(self):
        self.name = "rabbit"
    def run(self):
        print(f"This {self.name} runs")

class Hawk(Hunt):
    def __init__(self):
        self.name = "hawk"
    def fly(self):
        print(f"This {self.name} flies")

class Fish(Prey, Hunt):
    def __init__(self):
        self.name = "fish"
    def swim(self):
        print(f"This {self.name} swims")

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

rabbit.flee()
hawk.hunt()
fish.hunt()
fish.flee()

print(fish.alive)

#method overiding
class Animal():
    def eat(self):
        print("This animal is eating")

class Rabbit(Animal):
    def eat(self):
        print("This rabbit is eating a carrot")

rabbit = Rabbit()

rabbit.eat()

#method chaining
class Car():
    def turnOn(self):
        print("Car engine is on!")
        return self
    def drive(self):
        print("Car started moving!")
        return self
    def stop(self):
        print("Car stop moving!")
        return self
    def turnOff(self):
        print("Car engine is off!")
        return self

car = Car()

car.turnOn()\
    .drive()\
    .stop()\
    .turnOff()  # \using \ to continue the same line