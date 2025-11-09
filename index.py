# =====================================================================
# 🧩 INHERITANCE PRACTICE PACK (5 short tasks)
# =====================================================================

# 💪 LEVEL 1: Basic inheritance
# TODO: Create a class Vehicle with method start_engine() printing "Engine started".
# Then create a subclass Car that inherits from Vehicle and has method drive()
# printing "Car is moving".
# Finally, make a Car object and call both methods.

# class Mom(): 
#     def __init__ (self): 
#         print("All moms are moms")
    
#     def parenting(self):
#         print("Moms are parents")

# class Kid(Mom): 
#     def drive(self): 
#         print("Choo choo! ")
    

# kid1 = Kid(Mom)

# kid1.Kid()
# kid1.Kid.Mom()

# =====================================================================
# 🧠 OOP + INHERITANCE - SINGLE FILE MASTER EXERCISE
# =====================================================================

# 🎯 GOAL:
# Understand inheritance, overriding, super(), and composition.
# Run this file and watch how everything connects.

# =====================================================================
# LEVEL 1: BASIC INHERITANCE
# =====================================================================
class Vehicle:
    def start_engine(self):
        print("🚗 Engine started")

class Car(Vehicle):  # Car inherits from Vehicle
    def drive(self):
        print("🚘 Car is moving")

car1 = Car()
car1.start_engine()  # inherited from Vehicle
car1.drive()

print("\n" + "="*60)

#my regurgitation 

class House: 
    def blueprint(self): 
        print("This is the blueprint")
    
class Room(House): 
    def furniture(self): 
        print("you are in the room")

house1 = Room() #is this instuationation? 

house1.blueprint() #this is just the inherited method. seems kind of pointless? why can u do this outright instead of referencing the House()

house1.furniture() #why do we do this too? instead of like house1.Room(House)?




## =====================================================================
# 1️⃣ BASIC INHERITANCE — “Child borrows from Parent”
# =====================================================================

class Animal:
    # This is the "parent class" (also called the base or superclass)
    # It has a method (a function inside a class)
    def speak(self):
        print("Animal makes a sound")

# Dog is the "child class" (also called the derived or subclass)
# The (Animal) in parentheses means Dog automatically gets access
# to everything inside Animal (its methods, variables, etc.)
class Dog(Animal):
    def bark(self):
        print("Dog barks")

# Creating ("instantiating") an object from the child class
dog = Dog()

# ✅ The Dog class can use methods from Animal because it INHERITS them
dog.speak()   # uses parent's method
dog.bark()    # uses its own method


# =====================================================================
# 2️⃣ INHERITANCE WITH __init__ (constructor)
# =====================================================================

# The __init__ method runs automatically when you create a new object.
# It's like a "setup" or "blueprint" for each new instance.

class Animal:
    def __init__(self, name):
        # 'self.name' becomes a variable that belongs to each object
        self.name = name

# Dog is again inheriting from Animal
class Dog(Animal):
    def __init__(self, name, breed):
        # super() lets Dog call Animal’s version of __init__
        # without rewriting that logic
        super().__init__(name)
        self.breed = breed   # this one is unique to Dog

dog = Dog("Buddy", "Labrador")

# ✅ inherited from parent
print(dog.name)
# ✅ created in the child class
print(dog.breed)


# =====================================================================
# 3️⃣ METHOD OVERRIDING — “Child replaces Parent’s version”
# =====================================================================

class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    # 👇 same method name as parent = override
    def speak(self):
        print("Woof!")  # new behavior

dog = Dog()
dog.speak()   # prints "Woof!" (child version replaces parent’s)


# =====================================================================
# 4️⃣ USING super() INSIDE OVERRIDE — “Combine Parent + Child behavior”
# =====================================================================

class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def speak(self):
        # call parent's method FIRST
        super().speak()
        # then add your own stuff
        print("Dog sound after Animal sound")

dog = Dog()
dog.speak()
# Output:
# Animal sound
# Dog sound after Animal sound


# =====================================================================
# 5️⃣ WHY INHERITANCE IS USEFUL — “Don’t repeat yourself”
# =====================================================================

# Imagine we have multiple types of vehicles (Car, Bike)
# All can start an engine — but we don't want to rewrite that every time.

class Vehicle:
    def start_engine(self):
        print("Engine started")

class Car(Vehicle):
    def honk(self):
        print("Beep beep!")

class Bike(Vehicle):
    def ring(self):
        print("Ring ring!")

# ✅ Both Car and Bike can use start_engine() even though it's not in their class
car = Car()
bike = Bike()

car.start_engine()  # inherited from Vehicle
car.honk()          # its own method

bike.start_engine() # inherited
bike.ring()         # its own method


# =====================================================================
# 6️⃣ MINI RECAP YOU CAN MEMORIZE
# =====================================================================
# Parent/Base/Superclass → general category (Animal, Vehicle, etc.)
# Child/Subclass → specific type (Dog, Car, etc.)
# Inheritance syntax: class Child(Parent):
# super().__init__() → use parent’s setup
# Override → same method name in child replaces parent’s version
# Benefits: code reuse, less duplication, cleaner structure
