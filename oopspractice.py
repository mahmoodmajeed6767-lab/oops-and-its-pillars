# class myclass:
#     x= 5
# p1 = myclass() 

# del p1

# print(p1.x)

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age

# p1 = person("email",36)
# print(p1.name)
# print(p1.age)

# class person:
#     pass
# p1 = person()
# p1.name = "tobias"
# p1.age = 25 
# print(p1.name)
# print(p1.age)

# class person:
#     def __init__(self,name,age=18):
#         self.name = name 
#         self.age = age 

# p1 = person("email")
# p2 = person("tobias",25)

# print(p1.name,p1.age)
# print(p2.name,p2.age)

# class person:
#     def __init__(self,name,age,city,country):
#         self.name = name 
#         self.age  = age 
#         self.city = city
#         self.country = country
# p1 = person("linus",30,"oslo","norway")
# print(p1.name)
# print(p1.age)
# print(p1.city)
# print(p1.country)

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def greet(self):
#         print("hello, my name is "+self.name ,self.age)
# p1 = person("email",25)
# p1.greet()

# class person:
#     def __init__(self,name):
#         self.name = name 
#     def greet(self):
#         return "hello, " + self.name
    
#     def welcome(self):
#         message = self.greet()
#         print(message + "! Welcome to our website.")

# p1 = person("tobias")
# p1.welcome()

# class car:
#     def __init__(self,brand,model):
#         self.brand =  brand 
#         self.model = model 
# car1 = car("toyota","corolla")
# print(car1.brand)
# print(car1.model)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def celebrate_birthday(self):
#         self.age += 1
#         print(f"Happy birthday! You are now {self.age}")
# p1 = Person("Linus", 25)
# p1.celebrate_birthday()
# p1.celebrate_birthday()

