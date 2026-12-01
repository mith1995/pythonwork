class A:
    a = 10

    def display(self):
        print(self.a)

class B(A):

    a = 50

    def show(self):
        print("show calling")
        print(self.a)
        print(super().a)

b = B()
b.show()