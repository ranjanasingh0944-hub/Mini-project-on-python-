# SECTION 1: INTRODUCTION TO PYTHON

print("Name: Ranjana Singh")
print("Course: Introduction to Python")

num = 10
if num > 5:
    print("Number is greater than 5")

# Python is interpreted (runs line by line).
# Compiled languages convert full code before running.


# SECTION 2: VARIABLES AND DATA TYPES

a = 10
b = 3.5
c = "Hello"
d = True

print(type(a), type(b), type(c), type(d))

my_list = [1, 2, 3]
my_list.append(4)

my_tuple = (1, 2, 3)
# my_tuple[0] = 5  # Error (immutable)


# SECTION 3: OPERATORS, CONDITIONALS & LOOPS

x = 5
y = 2
print(x + y)
print(x > y)
print(x > 3 and y < 5)

num = 7
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

result = "Even" if num % 2 == 0 else "Odd"
print(result)

for i in range(1, 11):
    if i == 5:
        continue
    if i == 8:
        break
    print(i)


# SECTION 4: BUILT-IN DATA STRUCTURES

lst = [10, 20, 30]
lst.append(40)
lst.remove(20)
print(lst[0:2])

t = (1, 2, 3)
print(t[1])

d = {"name": "Ranjana"}
d["age"] = 18
d["name"] = "Singh"
del d["age"]

s = {1, 2, 2, 3}
print(s)

# List, dictionary, set → mutable
# Tuple → immutable


# SECTION 5: FUNCTIONS & MODULES

def add(a, b):
    return a + b

print(add(5, 3))

x = 10
def test():
    x = 5
    print("Local:", x)

test()
print("Global:", x)

def greet(name="Student"):
    print("Hello", name)

greet