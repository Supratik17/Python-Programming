def double():
    add = num * 2
    print(add)


while True:
    num = int(input("enter a number to double it: "))

    if num < 100:
        double()
    elif num == 100:
        con = int(input("Do you really want to exit? type 1 for yes\n 2 for no: "))
        if con == 1:
            print("Thank You! Bye")
            break;
        elif con == 2:
            print("Great!\nYou choose to continue!")
            continue;
        else:
            print("invalid input!")
            continue;      
    else:
        print("give number under 100!")


num = int(input("Enter the number of row you want to print: "))
for i in range(1,num+1):
    for j in range(1,i+1):
        print("*",end = " ")
    print(" ")

class Animal():
    leg = 4
    isalive = True

    def run(self):
        print(f"The {self.name} is running!")

    def sleep(self):
        print(f"The {self.name} is sleeping!")

class Human(Animal):
    def __init__(self):
        self.leg = 2
        self.name = "man"

class Cow(Animal):
    def __init__(self):
        self.name = "nandi"
    def moo(self):
        print(f"The {self.name} is moowing!")

human = Human()
cow = Cow()

human.run()
cow.run()
human.sleep()
cow.sleep()
cow.moo()

print(human.leg)
print(cow.leg)
print(cow.isalive)
