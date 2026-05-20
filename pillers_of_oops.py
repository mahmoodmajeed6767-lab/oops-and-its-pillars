# class person:
#     def __init__(self,fname,lname):
#         self.firstname = fname 
#         self.lastname = lname  
    
#     def printname(self):
#         print(self.firstname,self.lastname)
# x = person("ali","ahmad")
# x.printname()

# class student(person):
#     pass
# x = student("awais","mahmood")
# x.printname()


#######################################
# class person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
#         print("Person ka init chala")
    
#     def printname(self):               # ✅ ye line pehle nahi thi
#         print(self.firstname, self.lastname)

# class student(person):
#     def __init__(self, fname, lname):
#         super().__init__(fname, lname)
#         print("Student ka init chala")

# x = student("ali", "ahmad")
# x.printname()   # ab ye kaam karega: "ali ahmad" print hoga





# class animal:
#     def sound(self):
#         print("animal sound")

# class dog(animal):
#     def sound(self):
#         print("sound barking")

# class cat(animal):
#     def sound(self):
#         print("sound meow") 

# d = dog()
# c = cat()
# d.sound()
# c.sound()

###################
# class Shape:
#     def area(self):
#         print("Area calculate ho raha hai")


# class Circle(Shape):
#     def area(self):
#         print("Circle ka area")


# class Rectangle(Shape):
#     def area(self):
#         print("Rectangle ka area")


# # Objects
# c = Circle()
# r = Rectangle()

# # Method call
# c.area()
# r.area()

######################
class Computer:
    def __init__(self):
        self.cpu = self.cpu()
        self.ram = self.ram()
    class cpu:
        def process(self):
            print("processing data...")
    class ram:
        def store(self):
            print("storing data")
computer = Computer()
computer.cpu.process()
computer.ram.store()








