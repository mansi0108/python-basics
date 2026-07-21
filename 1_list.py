l=['1','2','-2','3','-4','5','-6','7','8','9']

# print(l)

# l2=list()
# print(l2)

# item=l[-1]
# print(item)


# for i in l:
#     print(i)

# if '2' in l:
#     print('2 is in the list')
# else:
#     print('2 is not in the list')

# len(l)
# print(len(l))

# l.append('10')  
# print(l)

# l.insert(1,'0')
# print(l)

# item=l.pop(-2)   # you can also pass the index in pop method to remove specific item
# print(item)

# l.remove('2')  # remove first occurrence of '2'
# print(l)    


#for sorting list
mylist=[-1,4,6,-3,2,3,5]
# mylist.sort()  # .sort method sorts the list in place so original list is changed
# print(mylist)

#for sort the list without changing the original list
# mylist2=sorted(mylist)  # sorted function returns a new sorted list
# print(mylist2)
# print(mylist)




# #for reversing the list
mylist.reverse()  # .reverse method reverses the list in place
# print(mylist)
# #for reversing the list without changing the original list
# mylist3=list(reversed(mylist)) # reversed function returns a new reversed list
# print(mylist3)

# # sorted() returns a list directly, so no need for list().
# # reversed() returns an iterator, so you need to use list() to convert it into a list.


#slicing 
my_list = [1,2,34,5,6,7,88]

a = my_list[:]
a.append(100)
print(my_list)
print(a)

# we want to reverse the list using slicing
reversed_list = my_list[::-1]
print(reversed_list)
# item=l.clear()
# print(item)  # clear method does not return anything



# #if want to create a list with same values multiple times
mylist4=[0]*10  # creates a list with 10 zeros
print(mylist4)

# mylist5=[1,2,3,4,5]


# newlist=mylist4 + mylist5  # concatenates two lists
# print(newlist)


# #for copying a list

# Shallow Copy: Copies the object but shares references to nested objects.
            #   - A shallow copy copies only the outer container, not the objects inside it.
# Deep Copy: Copies the object and recursively copies all nested objects, creating a completely independent duplicate.

#.copy(), list and [:] created sahllow copy . which crete new over object . but if the have nested object then refrenced will be shared with old list to . and modifying nedsted 
# object will also update in old list. 
# for overcoming this you have to use deepcopy() which create new refrence for all outer and inner object . 

list_fruits = ["banana", "apple", "orange"]
list_copy = list_fruits.copy()  # copy method creates a shallow(actual) copy of
print("list_org", list_fruits)
print("list_new", list_copy)
# this example doesn't expose the "shallow" nature because it contains only immutable strings.
list_copy.append("fruittt")
print("list_org", list_fruits)
print("list_new", list_copy)

list_org=["banana",["apple","oldfruit"],"orange"]
list_copy=list_org.copy()  # copy method creates a shallow(actual) copy of the list
# print("list_org",list_org)
# print("list_new",list_copy)
# list_copy.append("fruittt")
# print("list_org",list_org)
# print("list_new",list_copy)
# list_copy[1][1]="newfruit"
# print("list_org",list_org) # here nested object oldfurit is also updated to newfurit
# print("list_new",list_copy) #hre nested object updated to new fruit . 

#use deep copy for this
# import copy
# list_copy =copy.deepcopy(list_org)
# print("list_org",list_org)
# print("list_new",list_copy)
# list_copy[1][1]="newfruit"
# print("list_org",list_org) # here nested object oldfurit is not updated to newfurit
# print("list_new",list_copy)



# #for copying a list without changing the original list  
# list_copy2=list(list_org)  # list() function creates a shallow(actual) copy of the list
# print(list_copy2)


# # but when you using list without using list function it assign same reference
# list_copy2=list_org  # this creates a reference to the original list
# print(list_copy2)
# list_copy2[0]="kiwi"  # this will change the original list as well
# print(list_org)  # original list is changed




# #for copying a list with slicing        
# list_org = ["banana", "apple", "orange"]
# list_copy = list_org[:]  # Shallow copy using slicing
# list_copy[0] = "kiwi"  # Changing the first element in the copied list
# print(list_org)  # Output: ['banana', 'apple', 'orange'] (original list is unchanged)
# print(list_copy)
# #for copying a list with slicing
# list_copy4=list_org[::]  # slicing creates a shallow copy of the list
# print(list_copy4)

# #for copying a list with slicing
# list_copy5=list_org[::-1]  # slicing creates a shallow copy of the list
# print(list_copy5)


# #copy list with listcomprehension . its fast and efficient

# list_org = ["banana", "apple", "orange"]
# b= [fruit for fruit in list_org]  # List comprehension creates a shallow copy
# print(b)
