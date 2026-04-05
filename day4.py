# Addind the data in the list 

fruits=["apple","banana","kiwi","mango","orange"]
fruits[1]="banana"
print(fruits)



# Adding the data in the list 
# By four ways (append, insert, extend and concat) 

# append 

fruits=["apple", "banana"]
fruits.append("grapes")
print(fruits)

# insert 

fruits=["apple","mango","orange"]
fruits.insert(1,"banana")
fruits.insert(29,"watermelon")
print(fruits)


# Extend 


fruits=["apple","banana"]
cars=["BMW","toyota"]
fruits.extend(cars)
cars.extend(fruits)
print(fruits)
print(cars)


# Concat 

a=[1,2,3,4]
b=[5,6,7,8,]
c=a+b
print(c)


# Slicing in the python 

data=[1,2,3,4,5,6,7,8,9]

print(data[2:6])
print(data[:5])
print(data[5:])
print(data[:])


# Removing the data in python 

