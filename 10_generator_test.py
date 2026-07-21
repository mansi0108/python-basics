# # #generator are the functions that return object that can be iterated over and the special thing is that they generate the item inside the object lazy which means they generate the items only one at a time and only when you ask for it
# # # and becasue of this they are much more memory efficient than the normal functions 


# # def mygenerator():
# #     yield 1
# #     yield 2
# #     yield 3
# #     yield 4
# #     yield 5


# # g = mygenerator()
# # # for i in g :
# # #     print(i)

# # value= next(g)
# # print(value)

# # value= next(g)
# # print(value)
# # value= next(g)
# # print(value)






# def countdown(num):
#     print('strarting')

#     while num>0:
#         yield num
#         num -= 1


# cd = countdown(4)

# value = next(cd)
# print(value)
# value = next(cd)
# print(value)


# import sys

# def firstn(n):
#     nums=[]
#     num=0
#     while num<n:
#         nums.append(num)
#         num += 1
#     return nums


# def first_gen(n):
#     num=0
#     while num< n:
#         yield num 
#         num += 1




# mylist= firstn(10)

# print(mylist)

# mygen= first_gen(10)
# print(list(mygen))

#normal fibonacci function without generator
# def fibonacci(n):
#     a,b=0,1   
#     for _ in range(n):

#         print(a)
#         a,b=b,a+b
# fibonacci(10)

def fibonacci(limit):
    a,b=0,1
    while a < limit:
        yield a
        a,b=b,a+b

fib = fibonacci(10)
print(list(fib))