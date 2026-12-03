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

# __init__ is a special method in Python classes that is automatically called when a new instance of the class is created. It is used to initialize the attributes of the object. like a workshop where you set up the initial state of a car when it's built.

class Car:
    def __init__(self, make, model, year):
        self.make = make  # Public attribute
        self._model = model  # Protected attribute
        self.__year = year  # Private attribute

    # Getter for the private attribute __year
    def get_year(self):
        return self.__year
    # Setter for the private attribute __year
    def set_year(self, year):
        if year > 1885:  # The first car was invented around 1886
            self.__year = year
        else:
            raise ValueError("Year must be greater than 1885")
    # Example usage
car = Car("Honda", "Civic", 2020)
print(car.get_year())  # Output: 2020
car.set_year(2021)
print(car.get_year())  # Output: 2021

'''2. Inheritance

    Inheritance allows a class to acquire the properties and methods of another class. The class that inherits is called the subclass, and the class being inherited from is called the superclass.


    
    '''
#Example of Inheritance
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.__model = model

    def get_model(self):
        return self.__model

    def start_engine(self):
        return f"{self.make} {self.get_model()}'s engine started."

vehicle = Vehicle("Generic", "Vehicle")
print(vehicle.make)
print(vehicle.get_model())
print(vehicle.start_engine())
vehicle = Vehicle("Toyota", "Corolla")
print(vehicle.make)
print(vehicle.get_model())
print(vehicle.start_engine())


class Car(Vehicle):
    def __init__(self, make, model, year):
        super().__init__(make, model)  # Call the constructor of the superclass
        self.year = year

    def start_engine(self):
        return f"{self.year} {self.make} {self.get_model()}'s engine roars to life!"

car = Car("Honda", "Civic", 2020)
print(car.start_engine())  # Output: 2020 Honda Civic's engine roars to life!

'''3. Polymorphism
    Polymorphism allows methods to do different things based on the object it is acting upon.'''
#Example of Polymorphism

class Animal:
    def speak(self):
        raise NotImplementedError("Subclasses must implement this method")  
    #what is raise NotImplementedError?
    # The raise NotImplementedError statement is used to indicate that a method is intended to be overridden
    # For example, if we have a method that should be implemented by subclasses, we can use this statement to enforce that implementation.

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"
dog = Dog()
cat = Cat()
print(dog.speak())  # Output: Woof!
print(cat.speak())  # Output: Meow!

'''4. Abstraction

    In one  Line  Defination of Abstraction: Hiding the implementation details and showing only the functionality.

    Abstraction is the concept of hiding the complex implementation details and showing only the essential features of an object. It allows you to focus on what an object does instead of how it does it.
    In Python, abstraction can be achieved using abstract classes and methods from the abc module.
    '''
#Example of Abstraction
from abc import ABC, abstractmethod
# what is abc 
    # In one line definition: abc stands for Abstract Base Classes. It is a module in Python that provides the infrastructure for defining abstract base classes.
    
# ABC & abstractmethod are used to create abstract base classes and define abstract methods that must be implemented by subclasses.

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rectangle = Rectangle(5, 10)
print(f"Area: {rectangle.area()}")  # Output: Area: 50
print(f"Perimeter: {rectangle.perimeter()}")  # Output: Perimeter: 30
#Please let me know if you want me to explain any of the OOP concepts in detail or if you have any specific questions about the code!
#example of OOP in Python

#Q: What is the difference between a class and an object in Python?
#A: A class is a blueprint or template for creating objects, while an object is an instance of a class. A class defines the properties and behaviors that its objects will have, while an object is a specific realization of that class with its own unique state and behavior.

