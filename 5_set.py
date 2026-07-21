# sets: unordered, mutable, no duplicates
myset={1,2,3,4,5}
print(myset)


# myset2=set([1,2,3,4,5]) #you also use set with ireterable
# print(myset2)   

# myset3=set("hello") # this will create a set with unique characters
# print(myset3)  # this will remove the duplicate characters from string and the order will be aribtrary

#for emty set 
# myset={}
# print(type(myset)) # this will create a dict not a set

# for creating empty set you have to use set() method

# myset=set() 
# print(type(myset)) # this will create a set

myset.add(1) # this will add the element to set
print(myset)    
myset.add(2)
print(myset)
myset.add(3)
print(myset)    



# #use pop() method to remove the element from set
# # this will remove the random element from set
# myset.pop() # this will remove the random element from set
# print(myset)  # this will remove the random element from set
# # this will remove the random element from set


# # now for deleting elment 
# myset.remove(2) # this will remove the element from set
# print(myset)    

# #use discard() method to remove the element from set    
# myset.discard(3) # this will remove the element from set
# print(myset)
# # if you want to remove the element from set and you are not sure if it is present in set or not
# # then use discard() method     

# myset.discard(4) # this will not raise any error if element is not present in set
# print(myset)    
# # but if you use remove() method and element is not present in set then it will raise an error  
# # myset.remove(4) # this will raise an error if element is not present in set
# # print(myset)

# # for clearing the set
# myset.clear() # this will clear the set
# print(myset) # this will print empty set
# # for deleting the set
# del myset # this will delete the set
# # print(myset) # this will raise an error if you try to print the set after deleting it



# odds={1,3,5,7,9}
# evens={0,2,4,6,8}
# primes={2,3,5,7}

# u= odds.union(evens) # this will return the union of two sets
# print(u) # this will print the union of two sets

# i= odds.intersection(evens) # this will return the intersection of two sets 
# print(i) # this will print the intersection of two sets

# i=odds.intersection(primes) # this will return the intersection of two sets
# print(i) # this will print the intersection of two sets

setA={1,2,3,4,5,6,7,8,9}
setB={1,2,3,10,11,12}
# set B - set A = {10,11,12} 
diff=setB.difference(setA) # this will return the difference of two sets
print(diff) # this will print the difference of two sets  


# # this will return the symmetric difference of two sets inshort all the elemts which are not in both sets
# diff2=setB.symmetric_difference(setA) 
# print(diff2) # this will print the symmetric difference of two sets

# #this will not change the original set it will return a new set

# # this will change the original set it will return a new set
# setA.update(setB) # this will update the setA with setB
# print(setA) # this will print the updated setA



# #you can also perform intersection update

# setA.intersection_update(setB) # this will update the setA with intersection of setA and setB
# print(setA) # this will print the updated setA


# setA.difference_update(setB) # this will update the setA with difference of setA and setB
# print(setA) # this will print the updated setA


setA.symmetric_difference_update(setB) # this will update the setA with symmetric difference of setA and setB
print(setA) # this will print the updated setA


# new_setA={1,2,3,4,5,6}
# new_setB={1,2,3}
# mew_setC={7,89}
# print(new_setA.issubset(new_setB)) # this will return True if setA is subset of new_setB
# print(new_setB.issubset(new_setA)) # this will return True if setB is subset of new_setA
# print(new_setA.issuperset(new_setB)) # this will return True if setA is superset of new_setB
# print(new_setB.issuperset(new_setA)) # this will return True if setB is superset of new_setA


# print(new_setA.isdisjoint(mew_setC)) # this will return True if setA and setc are disjoint sets



# #you can also use frozenset() method to create a set which is immutable

# a = frozenset([1,2,3,4,5])
# print(a) # this will print the frozenset