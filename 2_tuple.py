#tupple: ordered, immutable, allows duplicate elements
# syntax: mytuple=("max",2,"boston")

mytuple=("max",2,"boston")
print(mytuple)

#aslo peranthises are optional . without paranthesis also a tuple

# mytuple2="max",2,"boston"
# print(mytuple2)


# # now when you want to tuple with only one element
mytuple3=("max")
print(type(mytuple3))  # this will not create a tuple with one element
# # this will create a string with one element
# # to create a tuple with one element you need to add a comma at the end
mytuple4=("max",)
print(mytuple4)  # this will create a tuple with one element

# #you can also create a tuple with tuple()
# create a tuple with tuple() function
# why we put array in () : because tuple() function takes an iterable as an argument and returns a tuple. so we need to pass an iterable to the tuple() function. and array is an iterable.

# mytuple5=tuple(["max",2,"boston"])
# print(mytuple5)  # this will create a tuple with three elements

my_typle=('a','b','c','d','d')
print(len(my_typle))

print(my_typle.count('d'))

print(my_typle.index('d'))

my_list=list(my_typle)
print(my_list)


my_tuple2=tuple(my_list)
print(my_tuple2)

#slicing of tuple
t1 = (1,2,3,4,5,6,7,8,9)
t2 = t1[2:5]
print(t2) # this will print (3,4,5)

t2 = t1[::2]
print(t2) # this will print (1,3,5,7,9)

t2 = t1[::-1]
print(t2) # this will print (9,8,7,6,5,4,3,2,1)



#unpacking of tuple
#also make sure you have to unpack whole tuple with exect number of variable . you can not unpack half tuple
my_tuple= "max",28, "boston"
name , age, city=my_tuple

print(name)
print(age)
print(city)

my_typule2=(0,1,2,3,4,5)

i1,*i2,i3=my_typule2

print(i1)
print(i3)
print(i2)  # this will give you the list of between elements. 



