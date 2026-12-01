from abc import ABC, abstractmethod

# Classes and Objects
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Ranjith", 18)
student.display()


# Encapsulation
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)
account.deposit(1000)
print("Balance:", account.get_balance())


# Inheritance
class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog = Dog()
dog.eat()
dog.bark()


# Polymorphism
class Cat:

    def sound(self):
        print("Cat says Meow")


class Cow:

    def sound(self):
        print("Cow says Moo")


animals = [Cat(), Cow()]

for animal in animals:
    animal.sound()


# Abstraction
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rectangle = Rectangle(10, 5)
print("Rectangle Area:", rectangle.area())
