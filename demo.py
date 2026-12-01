# txt = "I love apples,\tapple are my favorite fruit"
# format_txt = "For only {price:.2f} dollars!"


# print(txt.capitalize()) # First character convert into upper case
# print(txt.casefold()) # converts strings into lower case
# print(txt.center(100)) # Return centerd string with the space
# print(txt.count("apple")) # Returns the number of times a specified value occurs in a string
# print(txt.encode())
# print(txt.endswith("fruit!")) # Returns true if the string ends with the specified value
# print(txt.expandtabs(10))
# print(txt.find('are'))
# print(format_txt.format(price=50))
# print(txt.index("are"))
# print("txt23".isalnum()) # This characters are not alphanumeric: space!@#$%^&*()
# print("helloworld".isalpha())
# print("12345".isdecimal()) # Returns True if all characters in the strings are decimals: (0-9)
# print("12345".isdigit())
# print("hello world".islower())
# print("12356".isnumeric())
# print("  ".isspace())
# print("Hello Wordl".istitle())
# print("HELLO WORLD".isupper())
# print(txt.partition('are'))
# print(txt.replace('apple', 'mangeo', 1))
# print(txt.rfind('apple'))


# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]

# print(thislist[2:5])
# print(thislist[:4])
# print(thislist[2:])
# print(thislist[-4:-1])

# thislist[1] = "blackcurrant"
# thislist[1:3] = ["blackcurrant", "watermelon"]
# thislist[1:2] = ["blackcurrant", "watermelon"]
# thislist[1:3] = ["watermelon"]
# thislist.insert(2, "watermelon")
# thislist.append("orange")

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)

# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)

# thislist.remove("orange")
# thislist.pop(3)
# del thislist[1]
# del thislist
# thislist.clear()

# thislist.sort(reverse=True)
# thislist.reverse()

# mylist = thislist.copy()
# mylist = list(thislist)
# mylist = thislist[:]
# mylist[0] = "Angoor"
# print(mylist)
# print(thislist)

# list1 = ["a", "b", "c"]
# list2 = [1, 2, 3]

# list3 = list1 + list2
# print(list3)


""" Programming Excercise """

# Question 1: Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, between 2000 and 3200 (both included). The numbers obtained should be printed in a comma-separated sequence on a single line.

""" num_list = []
for num in range(2000, 3200):
    if num % 7 == 0 and num % 5 != 0:
        num_list.append(str(num))

print(", ".join(num_list)) """

# Question 2: Write a program which can compute the factorial of a given numbers. The results should be printed in a comma-separated sequence on a single line. Suppose the following input is supplied to the program: 8 Then, the output should be: 40320

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

# fact_num = 8
# for num in range(fact_num, 1, -1):
#     fact_num = fact_num * (num - 1)

""" def fact_num(num):
    if num == 0:
        return 1
    return num * fact_num(num - 1)

print(fact_num(8)) """

# Question 3: With a given integral number n, write a program to generate a dictionary that contains (i, i*i) such that is an integral number between 1 and n (both included). and then the program should print the dictionary. Suppose the following input is supplied to the program: 8 Then, the output should be: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input. Consider use dict()

""" #  method 1
def num_square(num):
    result = {}
    for i in range(1, num + 1):
        num_key = i
        num_val = i * i
        # result.update({num_key, num_val})
        result[num_key] = num_val

    return result

print(num_square(8))

# method 2
n = int(input())
d = dict()
for i in range(1, n + 1):
    d[i] = i * i

print(d) """

# Question 4: Write a program which accepts a sequence of comma-separated numbers from console and generate a list and a tuple which contains every number. Suppose the following input is supplied to the program: 34,67,55,33,12,98 Then, the output should be: ['34', '67', '55', '33', '12', '98'] ('34', '67', '55', '33', '12', '98')

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input. tuple() method can convert list to tuple     
   
# method 1
""" def generate_literals(*nums):
    conv_list = list(nums)
    print(f"{type(conv_list)} : {conv_list}")
    print(f"{type(nums)} : {nums}")

generate_literals(34,67,55,33,12,98) """

# mehtod 2
""" values = input()
num = values.split(",")
print(num)
print(tuple(num)) """

# Question 5: Define a class which has at least two methods: getString: to get a string from console input printString: to print the string in upper case. Also please include simple test function to test the class methods.

# Hints: Use init method to construct some parameters
""" 
class Demo:
    def __init__(self):
        self.word = ""

    def getString(self):
        self.word = input("Enter a word: ")        

    def printString(self):
        print(self.word.upper())

result = Demo()
result.getString()
result.printString() """

# Question 6: Write a program that calculates and prints the value according to the given formula: Q = Square root of [(2 * C * D)/H] Following are the fixed values of C and H: C is 50. H is 30. D is the variable whose values should be input to your program in a comma-separated sequence. Example Let us assume the following comma separated input sequence is given to the program: 100,150,180 The output of the program should be: 18,22,24

# Hints: If the output received is in decimal form, it should be rounded off to its nearest value (for example, if the output received is 26.0, it should be printed as 26) In case of input data being supplied to the question, it should be assumed to be a console input.

""" import math
def square_root(*values):
    C = 50
    H = 30

    for i in range(len(values)):
        sq_root = math.sqrt((2 * C * values[i]) / H)
        print(round(sq_root), end=", ")

square_root(100,150,180) """

# Question 7: Write a program which takes 2 digits, X,Y as input and generates a 2-dimensional array. The element value in the i-th row and j-th column of the array should be i*j. Note: i=0,1.., X-1; j=0,1,¡­Y-1. Example Suppose the following inputs are given to the program: 3,5 Then, the output of the program should be: [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]

# Hints: Note: In case of input data being supplied to the question, it should be assumed to be a console input in a comma-separated form.

""" x, y = map(int, input().split(","))
matrix = []
for i in range(x):
    row = []
    for j in range(y):
        row.append(i * j)
    matrix.append(row)

print(matrix) """

# Question 8: Write a program that accepts a comma separated sequence of words as input and prints the words in a comma-separated sequence after sorting them alphabetically. Suppose the following input is supplied to the program: without,hello,bag,world Then, the output should be: bag,hello,without,world

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
# thislist = ["without","hello","bag","world"]
# thislist.sort()

""" user_words = input("Enter the words: ")
thislist = user_words.split(",")
thislist.sort()
print(",".join(thislist)) """

""" 
items = [x for x in input("Enter the words: ").split(",")]
items.sort()
print(",".join(items)) """

# Question 9: Write a program that accepts sequence of lines as input and prints the lines after making all characters in the sentence capitalized. Suppose the following input is supplied to the program: Hello world Practice makes perfect Then, the output should be: HELLO WORLD PRACTICE MAKES PERFECT

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

# input_value = input()
# print(input_value.upper())
""" 
lines = []
while True:
    s = input()
    if s:
        lines.append(s.upper())
    else:
        break

# print(" ".join(lines))

for sentence in lines:
    print(sentence) """

# Question 10: Write a program that accepts a sequence of whitespace separated words as input and prints the words after removing all duplicate words and sorting them alphanumerically. Suppose the following input is supplied to the program: hello world and practice makes perfect and hello world again Then, the output should be: again and hello makes perfect practice world

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input. We use set container to remove duplicated data automatically and then use sorted() to sort the data.

# s = input()
# words = [word for word in sorted(set(s.lower().split(' ')))]
# print(" ".join(words))

# Question 11: Write a program which accepts a sequence of comma separated 4 digit binary numbers as its input and then check whether they are divisible by 5 or not. The numbers that are divisible by 5 are to be printed in a comma separated sequence. Example: 0100,0011,1010,1001 Then the output should be: 1010 Notes: Assume the data is input by console.

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
""" values = []
for bin in input().split(','):
    num = int(bin, 2)
    if not num % 5:
        values.append(bin)

print(','.join(values)) """

# Question 12: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. The numbers obtained should be printed in a comma-separated sequence on a single line.

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
# value = []
# for num in range(1000, 3001):
#     s = str(num)
#     if not int(s[0]) % 2 and not int(s[1]) % 2 and not int(s[2]) % 2 and not int(s[3]) % 2:
#         value.append(s)

# print(",".join(value))

# nums = [str(num) for num in range(1000, 3001) if (not int(str(num)[0]) % 2) and (not int(str(num)[1]) % 2) and (not int(str(num)[2]) % 2) and (not int(str(num)[3]) % 2)]
# print(",".join(nums))

# Question 13: Write a program that accepts a sentence and calculate the number of letters and digits. Suppose the following input is supplied to the program: hello world! 123 Then, the output should be: LETTERS 10 DIGITS 3

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
""" 
sentence = input()
letter = []
digits = []
for word in sentence.split(' '):
    for l in word:
        if l.isalpha():
            letter.append(l)

        if l.isnumeric():
            digits.append(l) 
            
print(f"LETTERS {len(letter)} DIGITS {len(digits)}") """

""" 
sentence = input()
d = {"LETTERS": 0, "DIGITS": 0}

for l in sentence:
    if l.isalpha():
        d["LETTERS"] += 1
    elif l.isnumeric():
        d["DIGITS"] += 1
    else:
        pass

print(f"LETTERS {d["LETTERS"]} DIGITS {d['DIGITS']}") """

# Question 14: Write a program that accepts a sentence and calculate the number of upper case letters and lower case letters. Suppose the following input is supplied to the program: Hello world! Then, the output should be: UPPER CASE 1 LOWER CASE 9

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
""" 
sentence = input()
d = {"upper_case": 0, "lower_case": 0}

for l in sentence:
    if l.isupper():
        d["upper_case"] += 1
    elif l.islower():
        d["lower_case"] += 1
    else:
        pass

print(f"UPPER CASE {d["upper_case"]} LOWER CASE {d['lower_case']}") """

# Question 15: Write a program that computes the value of a+aa+aaa+aaaa with a given digit as the value of a. Suppose the following input is supplied to the program: 9 Then, the output should be: 11106

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

""" number = input("Enter a number: ")
sum = 0
for i in range(1, 5):
    sum += int(number * i)

print(sum) """
""" 
a = input()
n1 = int( "%s" % a )
n2 = int( "%s%s" % (a,a) )
n3 = int( "%s%s%s" % (a,a,a) )
n4 = int( "%s%s%s%s" % (a,a,a,a) )
print(n1+n2+n3+n4) """

# Question 16: Use a list comprehension to square each odd number in a list. The list is input by a sequence of comma-separated numbers. Suppose the following input is supplied to the program: 1,2,3,4,5,6,7,8,9 Then, the output should be: 1,3,5,7,9

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

# numbers = [num for num in input().split(",") if int(num) % 2 != 0]
# print(",".join(numbers))

# Question 17: Write a program that computes the net amount of a bank account based a transaction log from console input. The transaction log format is shown as following: D 100 W 200

# D means deposit while W means withdrawal. Suppose the following input is supplied to the program: D 300 D 300 W 200 D 100 Then, the output should be: 500

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
""" 
amount = []
while True:
    transaction = input()
    trn_split = transaction.split(" ")
    
    if trn_split[0] == 'D':
        amount.append(int(trn_split[1]))
    elif trn_split[0] == 'W':
        neg_amount = f"-{trn_split[1]}"
        amount.append(int(neg_amount))
    else:
        break

print(f"Your avilable balance: {sum(amount)}")
 """

# Question 18: A website requires the users to input username and password to register. Write a program to check the validity of password input by users. Following are the criteria for checking the password:

# 1. At least 1 letter between [a-z]
# 2. At least 1 number between [0-9]
# 3. At least 1 letter between [A-Z]
# 4. At least 1 character from [$#@]
# 5. Minimum length of transaction password: 6
# 6. Maximum length of transaction password: 12 Your program should accept a sequence of comma separated passwords and will check them according to the above criteria. Passwords that match the criteria are to be printed, each separated by a comma. Example If the following passwords are given as input to the program: ABd1234@1,a F1#,2w3E*,2We3345 Then, the output of the program should be: ABd1234@1

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

""" import re

values = []
items = [x for x in input().split(",")]

for password in items:
    if not re.search("[a-z]", password):
        continue
    elif not re.search("[0-9]", password):
        continue
    elif not re.search("[A-Z]", password):
        continue
    elif not re.search("[$#@]", password):
        continue
    elif len(password) < 6 or len(password) > 12:
        continue
    else:
        pass
    values.append(password)

print(",".join(values))
 """

# Question 19: You are required to write a program to sort the (name, age, height) tuples by ascending order where name is string, age and height are numbers. The tuples are input by console. The sort criteria is: 1: Sort based on name; 2: Then sort based on age; 3: Then sort by score. The priority is that name > age > score. If the following tuples are given as input to the program: Tom,19,80 John,20,90 Jony,17,91 Jony,17,93 Json,21,85 Then, the output of the program should be: [('John', '20', '90'), ('Jony', '17', '91'), ('Jony', '17', '93'), ('Json', '21', '85'), ('Tom', '19', '80')]

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input. We use itemgetter to enable multiple sort keys.
""" 
from operator import itemgetter

l = []
while True:
    student = input()   
    if not student:
        break
    l.append(tuple(student.split(",")))

# print(sorted(l, key=itemgetter(0,1,2)))
print(sorted(l, key=lambda x: (x[0].lower(), x[1], x[2]) ))
 """

# Question 20: Define a class with a generator which can iterate the numbers, which are divisible by 7, between a given range 0 and n.

# Hints: Consider use yield
""" 
class DivisibleBySeven:
    def __init__(self, n):
        self.n = n

    def generator(self):
        for i in range(0, self.n + 1, 7):
            yield i

obj = DivisibleBySeven(50)

for num in obj.generator():
    print(num)
     """
""" 
def putNumbers(n):
    for i in range(0, n + 1, 7):
        yield i

for num in putNumbers(50):
    print(num)

 """    

# Question 21:  A robot moves in a plane starting from the original point (0,0). The robot can move toward UP, DOWN, LEFT and RIGHT with a given steps. The trace of robot movement is shown as the following: UP 5 DOWN 3 LEFT 3 RIGHT 2 ¡­ The numbers after the direction are steps. Please write a program to compute the distance from current position after a sequence of movement and original point. If the distance is a float, then just print the nearest integer. Example: If the following tuples are given as input to the program: UP 5 DOWN 3 LEFT 3 RIGHT 2 Then, the output of the program should be: 2

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

