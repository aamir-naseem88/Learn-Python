# print('Hello, World!') #shortcut key for comment "ctrl+/"

# a = 10
# b = 5

# print(a)
# print(b)
# print(a+b)
# print(40-20)

# declearing and assigning variables
# dynamically typed
# age = 20
# user_name = "Fatima"

# print(age)
# print(type(age))
# print(user_name)
# print(type(user_name))

"""
===========================================================================================
CHAPTER NO. 2: VARIABLES, CONSTANTS, INPUT AND OUTPUT 
===========================================================================================
"""

# variables
# it is a named container for saving value in the programe

# user_name = "Naila"
# user_age = 25
# is_teacher = True

# user_name, user_age, is_teacher = "Naila", 25, True

# a=b=c=d = 15
# print(a)
# print(b)
# print(c)
# print(d)

# print(user_name)      #for line duplicate "ctrl+shift+down arrow"
# print(user_age)
# print(is_teacher)

# user_name = "Fatima"

# print(user_name)

# rules for declearing variable name
# 1. we can not start variable name with number
# 2.we can not use keywords as variable name e.g if, break
# 3.space is not allowed in variable names e.g user name
# 4.python is case sensitive e.g user and User are different variable
# symbols can't be used e.g %, $ etc

# constants in python
# PI = 3.14
# COUNTRY = "PAKISTAN" #constant

# country = "Pakistan" #variable

# print(COUNTRY)

# PHP constant "DEFINE" JS "const"

# print and input in python
# input is used get data from user

# age = input("Enter your age: ")
# user_name = "Naila"

# print("My name is " + user_name + "and my age is: " + age)

# input()

# user_name = input("Enter your name: ")
# user_age = input("Enter your age: ")

# print(user_age)
# print(type(user_age))



"""
===========================================================================================
CHAPTER NO. 3: DATA TYPES AND TYPE CONVERSION (TYPE CASTING) 
===========================================================================================
"""
# user_name = "Fatima"  #snake case convention variable sytax variable_name = value
# user_age = 25
# is_student = True    

# print(type(user_name))
# print(type(user_age))
# print(type(is_student))

# STRING DATA TYPE

# my_string1 = "Python"
# my_string2 = 'Python'
# my_string3 = """Python is easy to learn &" \
# simple"""

# print(my_string1)                         
# print(type(my_string1))
# print(my_string2)
# print(my_string3)

# print(my_string1[0])
# print(my_string1[5])
# print(my_string1.upper())
# print(my_string1.lower())

# INT DATA TYPE
# interger +ve and -ve

# age = 25
# num = -98

# print(age)
# print(type(age))

# print(num)
# print(type(num))

# FLOAT DATA TYPE
# num1 = 23.6
# num2 = -89.0

# print(num1)
# print(type(num1))
# print(num2)
# print(type(num2))

# COMPLEX DATA TYPE

# num1 = 3 + 9j #scientific calculations, statistical calculations

# print(num1)
# print(type(num1))

# BOOLEAN DATA TYPE
# True and False

# is_arifa_student = True 

# print(is_arifa_student)
# print(type(is_arifa_student))

# NONE DATA TYPE
# none data type is used to intentionaly leave a variable blank

# student_name = "Fatima"
# student_marks = None 

# student_marks = 90

# print(student_marks)
# print(type(student_marks))


# COLLECTION DATA TYPES
# LIST DATA TYPE

# colors = ["Green", "Purple", "Yellow", "Black", "Green"] #this is list, in other languages list is array

# print(colors)
# # print(type(colors))

# # list is indexed based
# # print(colors[1])
# colors[3] = "Orange"
# print(colors)

# num_list = [1,2,3,4,5,1]

# print(num_list)
# print(num_list[11])

# TUPLE DATA TYPE
# my_number = (1,2,1,3,4)
# print(my_number) 
# print(type(my_number))
# print(my_number[0])
# my_number[0] = 10

# SET DATA TYPE
# my_set = {1,2,3,4,1,7,9}
# my_set1 = {"Purple", "Green", "Orange", "Green"}
# print(my_set)
# print(type(my_set))
# print(my_set1)
# print(type(my_set1))

# DICTIONARY DATA TYPE (IN OTHER LANGUAGES OBJECT)
# dict is used to store data about a thing in key value pair

# student_info = {
#     "name": "Naila",
#     "address": "Mansehra",
#     "marks": 98
# }

# # print(student_info)
# # print(type(student_info))
# print(student_info["address"])

# sytax
# list, tuple, set, dict
# variable sytax
# variable_name = value
# name_of_variable = [item1, item2, ...]
# for lists use []
# for tuple use ()
# for dict and set use {}

# TYPE CONVERSION (TYPE CASTING)

# explicit conversion
# we use function to convert the data type
# num1 = int(input("Enter number 1: "))
# num2 = int(input("Enter number 2: "))

# print(type(num1))
# print(type(num2))
# print(num1 + num2)

# implicit conversion
# python itself converts the data type

# a = 5
# b = 10.05
# result = a + b
# print(type(a))
# print(type(b))

# print(result)
# print(type(result))

# predefined functions for conversion
# int(), str(), bool(), set(), tuple(), float(), list()

# num = 1 #int
# print(type(num))
# change_data_type = bool(num)
# print(change_data_type)
# print(type(change_data_type))
# print(bool(num))

# my_abc = 'Fatima'
# print(list(my_abc))

"""
===========================================================================================
CHAPTER NO. 4: OPERATORS 
===========================================================================================
"""
# ARATHEMATIC OPERATORS
# +, _, *, /, %, //, **

# a = 10
# b = 5
# print(a+b) #add
# print(a-b) #subtruct
# print(a/b) #divide
# print(a*b) #multiply
# print(a//b) #floor
# print(a**b) #exponentiation
# print(a%b) #modulus

# x = 2
# y = 3
# result = x**y #2x2x2
# print(result)

# ASSIGMENT OPERATORS
# simple assignment "="

# a = None
# print(a)
# a = 10
# print(a)

# compound assigments
# +=, -+, *=, /=, %=, **=, //=

# m = 10
# n = 2

# m += n #m=m+10, m= 10+10 m=10**5 m=10//5 m=m+n
# print(m)

# COMPARISION OPERATORS
# == (equal), != (not equal), <, >, >=, <=

# a = 10
# b = 5
# print(a == b)
# print(a != b) #true
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)

# LOGICAL OPERATORS
# a = 10
# b = 5
# logical and
# print(a>b and b<a)
# print(a>b or a<b)
# print(not b>a)

"""
===========================================================================================
CHAPTER NO. 5: DECESION MAKING (IF, ELIF, ELSE) 
===========================================================================================
"""
# agar shop pe jao to
#      (mery liye icecream lana)

# sytax
# if codition:
#     code if condition is true

# age = 17

# if age >= 18:
#    print("You can vote!")

# if else

# if age >= 18:
#    print("You can vote!")
# else:
#    print("Sorry You can't vote")

# 1 bring ice cream
# 2 bring choclate
# 3 return money back

# marks = 60

# if marks >= 90:
#     print("Grade A")
# elif marks >= 70:
#     print("Grade B")
# elif marks >= 40:
#     print("Grade C")
# else:
#     print("Fail")

# short way of writing if else if ternary
# age = 18
# "You can vote!" if age>=18 else "You can't vote"




"""
===========================================================================================
CHAPTER NO. 6: LOOPS (for, while)
===========================================================================================
"""
# str1 = "Arifa"

# for i in str1:
#     print(str1)

# for
# fruits = ["Apple", "Banana", "Orange"]

# for x in fruits:
#     print(x)

# range() in for loop
# sytax
# for variable in range(start, end, steps):
#     #code

# print numbers from 0 to 9
# for x in range(0,10):
#     print(x)

# for x in range(2, 16):
#     print(x)

# for i in range(2,17,2):
#     print(i)

# while
# count = 1

# while count <= 5:
#     print(count)
#     count = count + 1 #count += 1

# break, continue, pass

# for i in range(1,10):
#     if i == 5:
#         break
#     print(i)

# for i in range(1,10):
#     if i == 5:
#         continue
#     print(i)

# for i in range(1,10):
#     pass #is used when we are intended to store a future value



# nail's query of loops

# end" " avoide line break
# str1 ="Arifa"
# str2 ="Nail"
# print(str1, str2)
# print(str1)
# print(str2)

# print(str1, end=" ")
# print(str2)

# print("Arifa " * 10)

# for outer in range(2): #0,1   total rotaion = outer * inner
#     for inner in range(3): #0,1,2
#         print("Outer Loop:", outer, "Inner Loop:", inner)

# for i in range(1,6): #outer loop is for lines
#     for j in range(i): #inner loop is for cols
#         print("*", end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()    

# my_row = 5
# for i in range(1, my_row+1):
#     for s in range(my_row - 1):
#         print(" ", end=" ")
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

"""
===========================================================================================
CHAPTER NO. 7: STRINGS AND STRING METHODS
===========================================================================================
"""

# my_name = "Arifa"
# my_name2 = 'Python'
# my_name3 = """Arifa
# and i learn python"""

# print(my_name)
# print(my_name2)
# print(my_name3)

# string concatination +

# print("My name is " + "Arifa")

# my_str = "Python"
# print(len(my_str))

# uper and lower methos
# print((my_str).upper())
# print((my_str).lower())

# strings are index based

# strings methods and operations


# len(), upper(), lower(), *, end" ", indexing, slicing[start,end,steps], strip(), lstrip(), rstrip(), replace(), count("a"), startswith("Py"), endswith(py),isdigit(), isalpha()

# print("My cat's name is wow") #My cat's name is wow

# my_str = "Fatima"

# print(len(my_str))
# print(my_str * 10)
# print(my_str[0])
# print(my_str[1:3])
# print(my_str[::-1])
# str2 = "     Noor    "
# print(str2.strip())
# print(str2.lstrip())
# print(str2.rstrip())

# new_str = "I love python"
# print(new_str.replace("python","java"))
# print(new_str.count("o"))

# print(my_str.startswith("Ta"))
# print(my_str.endswith("ma"))

# new_string = "123"
# print(new_string.isdigit())
# print(new_string.isalpha())

"""
===========================================================================================
CHAPTER NO. 8: LISTS AND LIST METHODS
===========================================================================================
"""

# my_list = ["Fatima", 25, True, 3.5]

# print(my_list[1])

# my_list[1] = 20

# print(my_list)

# Syntax: list[start:stop:step]
# nums = [10, 20, 30, 40, 50]

# print(nums[1:6:])   
# print(my_list[:2])   
# print(my_list[2:])  
# print(my_list[-2:])   
# print(my_list[::2])   
# print(nums[::-1]) #decending order  
# print(nums.append(60))
# print(nums)
# print(nums.pop())
# print(nums)

"""
===========================================================================================
CHAPTER NO. 9: TUPLES AND TUPLE METHODS
===========================================================================================
"""
# my_xyz = ("Fatima", 25, True, 3.5)
# print(my_xyz)
# print(type(my_xyz))

# print(my_xyz[0])
# nums = (1, 2, 5, 3, 2, 4)
# methods of tuple
# count()
# print(nums.count(2))   # 3  (how many times)
# index
# print(nums.index(3))   # 3  (position of first match)
# print(nums.index(2))   # 1

# len(), max(), min(), sum(), sorted(), tuple()
# print(len(nums))
# print(max(nums))
# print(min(nums))
# print(sum(nums))
# print(sorted(nums))
# print(tuple(nums))

# my_str = "Python"
# print(tuple(my_str))

# person = ("Ali", 25, "Lahore")   # packing

# print(person[0])
# print(person[1])
# print(person[2])



# name, age, city = person   # unpacking

# print(name)
# print(age)
# print(city)

# person = ("Ali", 25, "Lahore")

# for i in person:
#     print(i)

"""
===========================================================================================
CHAPTER NO. 10: SET AND SET METHODS
===========================================================================================
"""

# nums = {3, 1, 2, 3, 1}
# print(nums)
# print(set(list))
# nums = {1, 2, 3}
# nums.add(4)   # {1, 2, 3, 4}
# print(nums)
# nums.add(2)   # no change
# print(nums)

# nums.update([5, 6])
# print(nums)  

# nums = {1, 2, 3, 4}
# nums.remove(2)   # {1, 3, 4}
# nums.discard(2)   # no error
# nums.pop()   # removes a random item
# nums.clear()   # set()
# nums.remove(10)   # KeyError
# print(nums)
# nums.pop()
# print(nums)
# nums.pop()
# print(nums)

# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a | b)   # {1, 2, 3, 4, 5}
# print(a.union(b))   # {1, 2, 3, 4, 5}

# for i in a:
#     print(i)

"""
===========================================================================================
CHAPTER NO. 11: DICTIONARY AND DICTIONARY METHODS
===========================================================================================
"""
# my_list = [1,2,4,True, "Fatima"]
# print(my_list[4])

# my_dict1 = {
#     "Name":"Fatima",
#     "Age": 23
# }

# print(my_dict1)
# print(my_dict1["Name"])

# my_dict1["Age"] = 25
# print(my_dict1)

# my_dict1["Email"] = "fatima@example.com"
# my_dict1["is_student"] = True

# print(my_dict1)
# print(my_dict1.clear())

# methods of disctionary
# my_dict1 = {
#     "Name":"Fatima",
#     "Age": 23
# }
# values()
# print(my_dict1.values())
# keys()
# print(my_dict1.keys())
# pop(key) if a key is not available then throws error
# print(my_dict1.pop("Age"))
# print(my_dict1)

# popitem() removes last
# print(my_dict1.popitem())
# print(my_dict1)

# get(key,"Missing!") we can use second parameter
# print(my_dict1.get("Email"))
# setdefault(par1, para2) it add this if not exists

# clear()

# items()
# print(my_dict1.items())
# is used to loop through dict

# for key, value in my_dict1.items():
#     print(key, value)

# students = {"s1": {"name": "Ali"}, "s2": {"name": "Sara"}}
# for sid, info in students.items():
#     print(sid, info["name"])   


"""
===========================================================================================
loops revision and pattern
===========================================================================================
"""

# for i in range(3):      # Outer loop (0,1,2)
#     for j in range(2):  # Inner loop (0,1)
#         print(i, j)

# output
'''
0 0
0 1
1 0
1 1
2 0
2 1
'''

'''
How it works

When i = 0, the inner loop runs completely:

0 0
0 1

Then i = 1:

1 0
1 1

Then i = 2:

2 0
2 1

'''

"""
===========================================================================================
number table
===========================================================================================
"""

# for i in range(5): #5 line loop (5)
#     for j in range(5): #(0,1,2,3,4)
#         print(i + j, end=" ")
#     print()


"""
When i = 0

j	i+j
0	0
1	1
2	2
3	3
4	4

0 1 2 3 4

When i = 1
j	i+j
0	1
1	2
2	3
3	4
4	5

1 2 3 4 5

"""

"""
===========================================================================================
star pyramid
===========================================================================================
"""

# rows = 5

# for i in range(1, rows + 1): #i=1

#     # Spaces
#     for j in range(rows - i): 
#         print(" ", end="")

#     # Stars
#     for k in range(i):
#         print("* ", end="")

#     print()

# for i in range(5):
#     for j in range(i):
#         print(" ", "*")
# print()

"""
===========================================================================================
square of number
===========================================================================================
"""

# num = 1

# for i in range(1, 5):

#     for s in range(4 - i):
#         print(" ", end="")

#     for j in range(i):
#         print(num ** 2, end=" ")
#         num = num + 1

#     print()

"""
===========================================================================================
CHAPTER NO. 12: FUNCTIONS
===========================================================================================
"""
# stu_1 = "ali"
# stu_2 = "fatima"

# print(stu_1, 30+25)
# print(stu_2, 37+75)

# def my_add (a, b):
#     print(a+b)

# print(my_add(23,45))
# print(my_add(45,90))
# print(my_add(87,75))

# function sytax

# def function_name (parmeter1, parameter2, ....):
#     print(...)

# function types
# 1. user defined function
# 2. built-in function
# print(), len()

# simple function

# def arifa_function ():
#     print("Hello this is my function.")

# arifa_function()

# function with parameter
# def greet(name): #name is parameter
#     print("hello i m:", name)

# greet("arifa") #argument

# def greet(name = "Guest"): #name is parameter
#     print("hello i m:", name)

# greet()
# greet("naila")

# def naila_double (x):
#     print(x * 2)

# naila_double(5)

# print vs return


# multiple parameters

# def multiple_sum(*numbers):
#     print(numbers)
#     print(sum(numbers))

# multiple_sum(2,9,6,20)

# add_fun = lambda a,b: a + b

# print(add_fun(2,2))


