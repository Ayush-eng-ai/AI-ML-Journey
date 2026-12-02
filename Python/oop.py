'''# OOP Pillars in Python

What is OOP
    Think of a Car.
        • In OOP, a blueprint of a car is called a Class (it defines that a car has wheels, a color, and can drive).
        • Your actual red Honda parked outside is an Object made from that blueprint.
    
Divide  into OOP
    1. Encapsulation(Scurity)
    2. Inheritance(Reuse)
    3. Polymorphism(Flexibility)
    4. Abstraction(Simplicity)
    '''

'''1. Encapsulation
        Encapsulation is a concept that bundles the data (attributes) and methods (functions) that operate on the data within a single unit, typically a class. It restricts direct access to some of an object's components, which is a way of preventing unauthorized access.
         Access  Getters and Setters are used to access the private attributes of a class.
          three type data Public, Protected, Private
        
            Public: Accessible from anywhere.
            Protected: Accessible within the class and its subclasses (indicated by a single underscore prefix).
            Private: Accessible only within the class (indicated by a double underscore prefix).
           '''
from pyclbr import Class
# pyclbr is a built-in module in Python that provides a way to read and analyze Python class definitions without actually importing the modules. It allows you to inspect the structure of classes, including their methods and attributes, without executing the code.

Class Car:
    def __init__(self, make, model, year):
        self.__make = make  # Private attribute
        self.__model = model  # Private attribute
        self.__year = year  # Private attribute
        
