#dictionary: unordered, mutable, key-value pairs

mydict={"name":"max","age":28,"city":"boston"}
print(mydict)

mydict2=dict(name="max",age=28,city="boston")
print(mydict2)


value=mydict2["name"]
print(value)

# #dictionary is mutable
mydict["email"]='abc@xyz.com'
print(mydict)

del mydict['name']
print(mydict)

mydict.popitem()  # this will remove the last inserted item
print(mydict)

mydict.pop('age')   
print(mydict)




# mydict={"name":"max","age":28,"city":"boston"}


# mydict_cpy=mydict  # due to this both dict will point to same object in memory

# mydict_cpy['email']="max@xyz.com"

# print(mydict)
# print(mydict_cpy)

# # for making just copy use copy() method

# mydict_cpy= mydict.copy()  # this will create a new object in memory
# mydict_cpy['new']="new value"
# print(mydict)
# print(mydict_cpy)


# # you can also use dict() method to create a copy of dict
# mydict_cpy=dict(mydict)
# mydict_cpy['new']="new value"
# print(mydict)
# print(mydict_cpy)          




mydict={"name":"max","age":28,"email":"max@xyz.com"}
mydict_2=dict(name="mary",age=27,city="boston")
 

mydict.update(mydict_2)  # this will update the dict with new values
print(mydict)
# # this will not create a new dict
# # this will just update the existing dict
# # this will not return anything
# # this will not create a new dict


# #also you can use any immutable type as key number ,string and tuple
# mydict={3:9,6:36,9:81}
# print(mydict)

# value=mydict[3]
# print(value)

mytuple=(8,7)
mydict={mytuple:56} 
print(mydict)


# this will give you an error because list is mutable and unhashable and you can not use mutable type as key in dict. 
# so you can not use list as key in dict.
mylist=[1,2,3]
# mydict={mylist:56}  
