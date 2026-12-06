from os import name
class myown_abstraction:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print(f"my name is {self.name} and i am {self.age} years old")

my_inst=myown_abstraction("kranthi",90)
my_inst.run()