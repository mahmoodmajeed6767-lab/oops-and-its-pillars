# class Myclass:
#     x = 5
# p1 = Myclass()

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
#     def __init__(self,name,age,city,country):
#         self.name = name 
#         self.age = age 
#         self.city = city 
#         self.country = country
# p1 = person("ali",12,"multan","pakistan") 
# print(p1.name)
# print(p1.age)
# print(p1.city)
# print(p1.country)

    
# class person:
#     def __init__(self):
#         self.name = "name"
#         self.age = "age "
#     def greet(self):
#         print("hello, my name is " + self.name)
# p1 = person("ali",21)
# p1.greet()




# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def biodata(self):
#         print("my name is "+ self.name +"and my age",self.age) 
# p1 = person("awais ",25)
# p1.biodata()

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def biodata(self):
#         return "hello " + self.name 
# p1 = person("awais",21)
# print(p1.biodata())

# class person:
#     def __init__(self,name):
#         self.name = name 

#     def greet(self):
#         return "hello, " + self.name
    
#     def welcome(self):
#         message = self.greet()
#         print(message + " !Welcome to our website.")
# p1 = person("tobias")
# p1.welcome()


# class person:
#     def __init__(self,name):
#         self.name = name 
#     def name_func(self):
#         return " hello this is " + self.name
#     def call_funtion(self):
#         this_is_message = self.name_func() 
#         print("welcome to our website"+ this_is_message)
# p1 = person("ali")
# p1.call_funtion()


# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
# p1 = person("ahmad",21) 
# print(p1.name)
# print(p1.age)

# class car:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model
# car1 = car("toyota","corolla")
# print(car1.brand)
# print(car1.model)

# class car:
#     def __init__(self,brand,model):
#         self.brand = brand 
#         self.model = model 
# car1 = car("toyota","crolla")
# print(car1.brand,car1.model)

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
# p1 = person("ahmad",21)
# print(p1.name,p1.age)

# p1.age = 25
# print(p1.name,p1.age)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# p1 = Person("Tobias", 25)
# print(p1.age)
# p1.age = 26
# print(p1.age)

# class Person:
#     def __init__(self,name,age):
#         self.name =  name 
#         self.age = age 
# p1 = Person("Ali",21)
# print(p1.name)
# print(p1.age)

# del p1.age 
# print(p1.name)
# print(p1.age)



# class person:
#     human = "homosapiens"
#     def __init__(self,name):
#         self.name = name  
# p1=person("Ali")
# p2=person("ahmad")
# print(p1.name)
# print(p2.name)
# print(p1.human)
# print(p2.human)

# class person:
#     human = "human"
#     def __init__(self,name):
#         self.name = name
# p1 =person("ali")
# p2 = person("ahmad")
# p2 = person("raza")
# person.human = "homo_sapaens"
# print(p1.name)
# print(p2.name)
# print(p2.name)
# print(p1.human)
# print(p2.human)

# class person:
#     def __init__(self,name):
#         self.name = name
# p1 = person("ali")
# p1.city = "multan"
# p1.age = 25 
# print(p1.name)
# print(p1.city)
# print(p1.age)

# class person:
#     def __init__(self,name):
#         self.name = name 
#     def another_fun(self):
#         return f"i'm {self.name} and i am looser."

# p1 = person("awais")
# print(p1.another_fun())

# class person:
#     def __init__(self,name):
#         self.name = name 
    
#     def greet(self):
#         print("hello, my name is " + self.name)
# p1= person("awais")
# p1.greet()

# class calculator:
#     def addition(self,a,b):
#         return a+b
#     def multiplication(self,a,b):
#         return a*b
# cal = calculator()
# print(cal.addition(10,20))
# print(cal.multiplication(10,10))


# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def get_info(self):
#         return f"{self.name} is {self.age} years."
# p1 = person("tobias",21)
# print(p1.get_info()) 

# class my_intro:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def intro(self):
#         self.age += 1
#         return f"hello! {self.name} happy birthday and your age is {self.age}"
# intro1 = my_intro("Ali",21)
# print(intro1.intro())
# print(intro1.intro())

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age 
#     def __str__(self):
#         return f"{self.name} ({self.age})"
# p1 = person("tobias",21)
# print(p1.__str__())

# class person:
#     def __init__(self,name):
#         self.name = name 
#     def greet(self):
#         print("hello!")
# hi = person("Ali") 
# del person.greet
# try:
#     hi.greet()
# except Exception as e:
#     print(e)


# class person:
#     def __init__(self,name):
#         self.name = name 
#     def greet(self):
#         print("hello!")
# hi = person("Ali") 
# del person.greet
# hi.greet()


