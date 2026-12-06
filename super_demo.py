# =====================================================================
# 1. BEGINNER LEVEL: Extending the Parent Constructor (__init__)
# =====================================================================
# In single inheritance, super() is used to call the parent class's
# __init__ method so that the child inherits all parent attributes.

class Animal:
    def __init__(self, name):
        self.name = name
        print(f"Animal initialized: {self.name}")

class Dog(Animal):
    def __init__(self, name, breed):
        # super() finds the parent class (Animal) and calls its __init__
        super().__init__(name)
        self.breed = breed
        print(f"Dog initialized: {self.breed}")

print("--- 1. Beginner Level: Constructor Inheritance ---")
dog = Dog("Buddy", "Golden Retriever")


# =====================================================================
# 2. INTERMEDIATE LEVEL: Extending Parent Methods
# =====================================================================
# super() is not just for __init__. You can use it to call any parent method,
# allowing you to build on top of parent functionality instead of replacing it.

class Worker:
    def work(self):
        return "Working hard"

class Manager(Worker):
    def work(self):
        # Call the parent's work method and append manager tasks
        parent_work = super().work()
        return f"{parent_work} and delegating tasks"

print("\n--- 2. Intermediate Level: Method Extension ---")
mgr = Manager()
print(mgr.work())


# =====================================================================
# 3. PRO LEVEL: Multiple Inheritance & Method Resolution Order (MRO)
# =====================================================================
# In Python, super() does not simply mean "call parent class".
# It actually delegates calls to the NEXT class in the Method Resolution Order (MRO).
# This is crucial for solving the "Diamond Problem" in cooperative multiple inheritance.

class A:
    def __init__(self):
        print("A's init")

class B(A):
    def __init__(self):
        print("B's init start")
        super().__init__()  # Calls the next class in MRO (which is C, not A!)
        print("B's init end")

class C(A):
    def __init__(self):
        print("C's init start")
        super().__init__()  # Calls the next class in MRO (which is A)
        print("C's init end")

class D(B, C):
    def __init__(self):
        print("D's init start")
        super().__init__()  # Calls B (the first parent in MRO)
        print("D's init end")

print("\n--- 3. Pro Level: Multiple Inheritance and MRO ---")
print("MRO for class D:", [cls.__name__ for cls in D.__mro__])
# Expected MRO: D -> B -> C -> A -> object

print("\nInitializing D:")
d = D()
