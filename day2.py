a=5
b=6
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)
print(a<b)
print(a>b)



name1="Utshav"
name2="Limbu"
print(name1==name2)

# helllo
# Logiccal Operator
age=15
citizen=True
print(age>=18 and citizen)


# Input function

num1=int(input("Enter a 1st number :"))
num2=int(input("Enter a 2nd number :"))

print(type(num1), type(num2))
print("The Subtraction is :", num1-num2)


name=input("Enter your name :")
age=input("Enter your age :")
adddress=input("Enter your address :")

print("My name is",name,"and","my age is",age,"and","I live in",adddress)


# Using the Operators
name=input("Enter your name :")
age=input("Enter your age :")
adddress=input("Enter your address :")

print("My name is " + name + "and i am " + age + "I am from "+adddress)



    # Conditin
    #if condition
a=int(input("Enter a number"))
b=int(input("Enter a 2nd number"))

if(a>b):
   print(a, "is the greatest number")

# If-else condition

 
a=int(input("Enter a number"))
b=int(input("Enter a 2nd number"))

if(a>b):
   print(a, "is the greatest number")
else:
   print(b, "is the greatest number")   




# hello

print(5==5.0)


# = vs is

a=5
b=6
print(a==b)
print(a is b)

# Strings are compared alphabitically

print("apple">"banana")


# or returns the true value?

print(0 or 5)

x=0
if x:
   print("Hello")
else:
   print("Bye")   

# elif="else if"


marks=85
if marks>=90:
   print("A")
elif marks>=70:
   print("B")
else:
   print("Fail")      


# First true condition runs (Other get ignored)

x=10
if x>5:
   print("A")
elif x>9:
   print("B")   