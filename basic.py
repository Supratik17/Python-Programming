
#first program
print("Hello World")
#variable
a = "Hello"
b =  10
print(a, b)

#user input
c = input("Enter your name: ")
print("hello "+ c)

#basic math operation
a = int(input("enter a number: "))
b = int(input("enter another number: "))

print(a + b)
print(a - b)
print(a * b)
print(a / b)

#if statement

n = int(input("enter a number to check even or odd: "))
if(n % 2 == 0):
    print("the number is even.")
else:
    print("the number is odd.")

#conditonal operations

n = int(input("enter a number: "))

for i in range(1,n+1):
    for j in range(i):
        print("* ", end = "")
    print()

#while
n = int(input("enter a number:"))
i = 1
while i<=n:
    print(i)
    i += 1
else:
    print("end")

#tuple

city = ("kolkata","delhi","mumbai","itanagar")

print(city)
print(city.count("kolkata"))
print(city.index("mumbai"))

#set
city = {"kolkata","mumbai","chennai","delhi"}
town = {"delhi","itanagar", "imphal","aizwal"}

print(city)
city.add("guwahati")
print(city)
city.remove("guwahati")
print(city)
city.clear()
print(city)
union_set = city.union(town)
print(union_set)
intersection_set = city.intersection(town)
print(intersection_set)

#dictionary
capitals= {"India":"New Delhi",
           "nepal":"Kathmandu",
           "Bhutan":"Thimpu"}
print(capitals)
print(capitals.items())
print(capitals.keys())
capitals.clear()
capitals.update({"China":"Bejing"})
print(capitals)

#lists
items = ["laptop","mouse","keyboard","monitor"]
print(items)

items.append("usb")
print(items)
items.insert(1,"cable")
print(items)
items.remove("monitor")
print(items)
print(items.count("usb"))
items.clear()
print(items)

#function
def hello():
    print("hello " + name)

name = input("enter your name: ")
hello()

#return statement

def multiply(number1,number2):
    result= number1 * number2
    return result

x = multiply(4,9)

print(x)

#nested functon
print(abs(round(float(input("enter a number: ")))))

#args argument

def add(*args):
    sum = 0
    for i in args:
        sum += i
    return sum

print(add(1,2,3,4,5,6,7,8))

#random module

import random
x = random.randint(1,6)
print(x)
y = random.random()
print(y)

mylist = ['rock','paper','scissors']
z = random.choice(mylist)
print(z)

cards = [1,2,3,4,5,6,7,8,9,"j","Q","K","A"]
random.shuffle(cards)
print(cards)

#exeption handling

try:
    a = int(input("enter a number: "))
    b = int(input("enter another number: "))
    result = a / b
    print(result)
except Exception as e:
    print(e)
    print(("something went wrong :("))


#file detection

import os
path = "F:\\Python\\test.txt"

if os.path.exists(path):
    print("that location exists.")
    if os.path.isfile(path):
        print("this is a file.")
else:
    print("that location doesn't exists.")

#read a file
path = "F:\\Python\\test.txt"
with open(path) as file:
    print(file.read())

#write a file
text = "this is sample text to add"
path = "F:\\Python\\test.txt"
with open(path,'w') as file:
    file.write(text)

#copy a file

import shutil
shutil.copyfile('test.txt','copy.txt')
shutil.copy('test.txt','copy.txt')
shutil.copy2('test.txt','copy.txt')

#move a file
import os
source = "copy.txt"
destination = "F:"

os.replace(source,destination)

#delete a file
import os
path = "F:\\Python\\copy.txt"
os.remove(path)

#access modules
import module as md
md.hello()
md.bye()

# walrus operator :=
print(happy := True)

#print without using print
say = print
say("This is how its works! :o")

#higher order function

def loud(text):
    return text.upper()

def quiet(text):
    return text.lower()

def hello(func):
    text = func("Hello!")
    print(text)

hello(loud)
hello(quiet)


# another example
def divisor(x):
    def dividend(y):
        return y/x
    return dividend

divide = divisor(2)
print(divide(10))



#sort method in list

students = ["Jack","Joe","Eve","Adam"]

students.sort(reverse= True)
for i in students:
    print(i)

students = [("Jack","D",45),
            ("Joe","A",80),
            ("Eve","F",30),
             ("Adam","B",70)]

grade = lambda grades:grades[1]
students.sort(key = grade)
for i in students:
    print(i)

