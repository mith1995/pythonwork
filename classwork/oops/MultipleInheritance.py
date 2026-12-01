class A:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        print(self.name, self.email)

class B:

    def __init__(self, name, email, phone):
        self.name = name
        self.email = name
        self.phone = phone

    def display(self):
        print(self.name, self.email, self.phone)

class C(B, A):

    def __init__(self, name, email, phone):
        super().__init__(name, email, phone)

c = C("roy", "roy@gmail.com", 9658741235)
c.display()