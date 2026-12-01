class Test:
    id = 10
    _name = "John" # Protected Modifier
    __email = "john@gmail.com" # Private Modifier

t = Test()
print(dir(t))
print(t.id)
print(t._name) # Never Access Publicly only access in dervied (sub class) class
print(t._Test__email) # Never Access to publicly and in sub class

class Student:
    __id = 10

    def get_id(self):
        return self.__id
    
    def set_id(self, a):
        self.__id = a

s = Student()
s.set_id(100)
print(s.get_id())