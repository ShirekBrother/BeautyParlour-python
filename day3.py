x=int(input("Enter your marks :"))
if (90<=x>100):
    print("A+")
elif(x>=80):
    print("A")
elif(x>=70):
    print("B+")
elif(x>=60):
    print("B")
else:
    print("Fail")      




# Using the Logical Operator

marks=float(input("Enter a marks :"))
if (marks>3.6 and marks<=4):
    print("A+")
elif(marks>=3.2 and marks<=3.6):
    print("A")
elif(marks>=3.2 and marks<=2.8):
    print("B+")
elif(marks>=2.8 and marks<=2.4):
    print("B")
else:
    print("Fail")                




# Nasted if condition

marks=int(input("Enter a marks"))
if (marks>=90 and marks<=100):
    print("A+")
    if(marks==98):
        print("You are the top one")
    elif(marks==90):
        print("You are lucky to A+")
else:
    print("Pass")        



# Single line if


hello=[1,2,"Utshav",4,5]
print(hello)
print(len(hello))
print(hello(2))

# Lists in the python programming language

data=["Utshav",1,True,4.6]

fruits=["apple","banana","grapes","kiwi","mango","papaya","watermelon"]
print(fruits[2])
print(fruits[5])
print(fruits[-0])
print(fruits[-4])
fruits[2]="guava"
fruits[-2]="pineapple"
print(fruits)

# Adding the element in the list


fruits=["apple","banana","guava"]
fruits.append("kiwi")  
fruits.insert(1,"blueberry")
print(fruits)

# Removing the elements from the list

fruits=["apple","banana","grapes","kiwi","orange"]
fruits.remove("banana")
fruits.pop()
fruits.pop(1)
print(fruits)

# Loop through list

fruits=["apple","banana","mango"]
for i in fruits:
    print(i)


# list length

data=[1,"Utshav",True,2.3]
print(len(data))    

# Slicing(Getting the multiple data)

data=[1,2,3,4,5,6,7,8,9]
print(data[3:8])

# Nasted list 

matrix=[[0,1],[2,3],[4,5],[6,7,8,9]]

print(matrix[2][1])
print(matrix[3][3])


