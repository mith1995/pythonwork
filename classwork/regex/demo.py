import re

# st = "sun rises in rks in"

# k = re.match("s", st)
# k = re.search("in", st)
# k = re.findall("in", st)
# k = re.finditer("in", st)
# print(next(k).span())
# print(next(k).span())

# k = re.sub("in", "on", st)
# k = re.split(" ", st)
# print(k)

# k = re.findall('s.n', "sun risn in rks in")
# k = re.findall('^in', "sun risn in rks in")
# k = re.findall('in$', "sun risn in rks in")
# k = re.findall('sa*n', "sun risn in rks in")
# k = re.findall('su+n', "sun risn in rks in")
# k = re.findall('su?n', "sun risn in rks in")
# print(k)

k = re.match(r"^[0-9]{10}$", "1234567890")

if k is not None:
    print('valid')
else:
    print('Invalid')

k = re.match(r"^[0-9a-zA-z._]+@[a-zA-Z]+\.[a-zA-Z]{2,4}$", 'mithleshpal789@gmail.com')

if k is not None:
    print("email valid")
else:
    print("email not valid")

user_name = re.match(r"^[a-zA-Z]{2,10}$", "mithPal")

if user_name is not None:
    print("username valid")
else:
    print("username not valid")

password = input("Enter a password: ")
# p = re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*])[A-Za-z\d!@#$%^&*]{5,15}", password)

# if p is not None:
#     print("Password is valid")
# else:
#     print("Only 5 to 15 characters allowed and accepted at least 1 lower, l upper, and 1 special character")

if re.match(r"^(?=.*[a-z])", password) is None:
    print("At least 1 small letter accepted")
elif re.match(r"^(?=.*[A-Z])", password) is None:
    print("At least 1 capital letter accepted")
elif re.match(r"^(?=.*\d)", password) is None:
    print("At least 1 digit allowed")
elif re.match(r"^(?=.*[!@#$%^&*])", password) is None:
    print("At least one special character")
else:
    print("password valid")