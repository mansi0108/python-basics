# compare the list and tupple
# tupple is immutable and list is mutable. so you can not change the elements of tuple but you can change the elements of list. 
# also tuple is faster than list because tuple is immutable and list is mutable. 
# so tuple is more memory efficient than li  st. also tuple is hashable and list is not hashable. 
# so you can use tuple as a key in dictionary but you can not use list as a key in dictionary.
import sys

my_list=[0,1,2,"hello",True]
my_tuple=(0,1,2,"hello",True)

print(sys.getsizeof(my_list),"byts")
print(sys.getsizeof(my_tuple),"byts")



import timeit
# timeit.timeit(stmt, setup, number)  # this will give you the time
# list is taken more time to create than tuple because list is mutable and tuple is immutable.
print(timeit.timeit(stmt="[0,1,2,3,4,5]", number=1000000))  # this will give you the time taken to create a list with 1000000 elements
print(timeit.timeit(stmt="(0,1,2,3,4,5)", number=1000000))  # this will give you the time taken to create a tuple with 1000000 elements