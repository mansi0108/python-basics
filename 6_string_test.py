# ordered, immutable, text representation, sequence of characters
my_string="hello"
print(my_string)


my_string="hello world"
# char=my_string[0]
# print(char)

# my_string[0]="H"  # this will raise an error because string is immutable
# print(my_string)

# my_string="        hello world     "
# print(my_string.strip())  # this will remove the leading and trailing spaces. this will not change original stirng implace . it will return new string . bcz string is immutable
# print(my_string)


my_string="hello world"
my_string.upper()  # this will return new string with all characters in upper case
my_string.lower()  # this will return new string with all characters in lower case
my_string.startswith("hello")  # this will return True if string starts with "hello" otherwise False    
my_string.endswith("world")  # this will return True if string ends with "world" otherwise False    
# my_string.find("l")  # this will return the index of first occurrence of "l" in string. if not found then it will return -1 
# my_string.rfind("l")  # this will return the index of last occurrence of "l" in string. if not found then it will return -1
# my_string.count("l")  # this will return the number of occurrences of "l" in string
# my_string.replace('world','universe')  #this will not modify the orignal stirng it will return new string and incase if you have a typo error then it dont do anything it will return original string

# # list and string
my_string='how are you doing'
my_list = my_string.split(" ") # by defualt its space . you can mention , . etc
print(my_list)

new_string= ' '.join(my_list)
print(new_string)

my_list= ['a'] * 6
print(my_list)


# my_string=''


# from timeit import default_timer as timer

# start= timer()
# #this is bad python code as every += it create new string and assign it to past string . which is very expensive . 
# for i in my_list:
#     my_string +=i
# print(my_string)
# stop=timer()
# print(stop-start)


# start=timer()
# my_string = ''.join(my_list)
# print(my_string)
# stop=timer()
# print(stop-start)



# # % , .format(){} , f-strings

# var  = "Tom"
# var2= 3.12
# my_string = " the variable is %s" % var    # if number then %d, if float %f
# print(my_string)

# my_string = " the variable is {} and {:.2f}".format(var,var2)    
# print(my_string)



# my_string = f" the variable is {var} and {var2:.2f}"    
# print(my_string)


