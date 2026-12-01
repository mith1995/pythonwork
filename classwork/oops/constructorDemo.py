class Student:

    #class attribute
    clg = 'ABC'

    def __init__(self, name, email, age):
        #Instance attribute
        self.name = name
        self.email = name
        self.age = age

    def display(self):
        print(self.name, self.email, self.age)

    @classmethod
    def run(cls):
        print(cls.clg)

    @staticmethod
    def show():
        print("Call static method")

s = Student("John", "john@gmail.com", 23)
s.display()
s.run()
s.show()

# s1 = Student("Mathew", "mahtew@gmail.com", 35)
# s1.display()

Student.run()
Student.show()


# class Product:

#     def __init__(self, name, price, qty):
#         self.name = name
#         self.price = price
#         self.qty = qty

#     def display_info(self):
#         print(f"Prorduct is {self.name} and It's price ${self.price}, now avalible are in stocks {self.qty}")

# frok = Product("Short Frok", 170, 90)
# frok.display_info()