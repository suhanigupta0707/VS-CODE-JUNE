#if else condition

""" marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
 """

""" num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")
 """


#for loop

""" for i in range(1, 11):
    print(num, "x", i, "=", num * i)

total = 0
 """
""" for i in range(1, 11):
    total = total + i

print("Sum =", total)
 """
#while loop

"""  i = 1

while i <= 5:
    print(i)
    i += 1
 """
""" i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Sum =", total)
 """
#classes and object

""" class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

student1 = Student("Alice", 20)
student2 = Student("Bob", 22)

student1.display()
student2.display()
 """
""" class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def display_balance(self):
        print("Current Balance:", self.balance)

account = BankAccount("John", 5000)

account.deposit(1000)
account.display_balance()
 """
#abstraction
""" 
from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

# Child class
class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Child class
class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Creating objects
dog = Dog()
cat = Cat()

dog.sound()
cat.sound()
 """
#array

""" from array import *

numbers = array('i', [10, 20, 30, 40, 50])

print(numbers[0])  
print(numbers[2])   
print(numbers[-1])  
 """
""" from array import *

numbers = array('i', [10, 20, 30, 40, 50, 60])

print(numbers[1:4])   
print(numbers[:3])    
print(numbers[2:])    
print(numbers[::2])   
 """

""" from array import *

numbers = array('i', [10, 20, 30, 40, 50])

print(numbers[-1])  
print(numbers[-2])    """


""" def binary_search(arr,target):
    left=0
    right=len(arr)-1

    while left<=right:
        mid=(left+right)//2

        if arr[mid]==target:
            print("element found at index:",mid)
            return mid
        else arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return -1

sorted_arr=[2,3,4,5,6,7,8,9,10,11]
target=5
result=binary_search(sorted_arr,target)
 """

#break and continue
""" 
for i in range(1, 10):
    if i == 5:
        break
    print(i)


for i in range(1, 6):
    if i == 3:
        continue
    print(i)
 """

#strings
""" name = "Python"

print(name[0])
print(name[-1])
print(name.upper())
print(name.lower())
print(len(name))

text = "Programming"

print(text[0:6])
print(text[3:])
print(text[:5])
print(text[::-1])
 """


#list
""" fruits = ["Apple", "Banana", "Mango"]

print(fruits)

fruits.append("Orange")

print(fruits)
 """


""" numbers = [10,20,30,40,50]

print(numbers[1:4])
print(numbers[::-1])
 """


#dictionary
""" student = {
    "Name":"Smayra",
    "Age":20,
    "Course":"B.Tech"
}

print(student["Name"])
 """

""" 
square = lambda x: x*x

print(square(5))
 """


""" def fact(n):
    if n == 1:
        return 1
    return n * fact(n-1)

print(fact(5))

 """

#excepion handeling
""" try:
    a = 10
    b = 0
    print(a/b)

except ZeroDivisionError:
    print("Cannot divide by zero")
 """


#arrays

""" arr = [10,20,30,40]

print(arr[0])
print(arr[2])

arr.append(50)

print(arr)
 """

""" for i in range(5):
    for j in range(i+1):
        print("*", end="")
    print()
 """


""" num = 17

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
 """






















