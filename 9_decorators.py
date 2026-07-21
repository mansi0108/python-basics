# there are two types of decorators:

#1. function decorators
import functools

# arags and kwargs are used to pass a variable number of arguments to a function.
# what is arg and kwargs in python? --> *args is used to pass a variable number of non-keyword arguments to a function, while **kwargs is used to pass a variable number of keyword arguments to a function.
# what is key word and non-keyword arguments in python? --> Keyword arguments are passed to a function by explicitly naming the parameter and providing a value, while non-keyword arguments are passed to a function by position, without explicitly naming the parameter.
# exmple of keyword and non-keyword arguments in python
#  keyword arguments: def greet(name, age): print(f"Hello {name}, you are {age} years old.") greet(name="Alice", age=30)
#  non-keyword arguments: def greet(name, age): print(f"Hello {name}, you are {age} years old.") greet("Alice", 30)

def start_end_decorator(func):
    def wrapper(*args, **kwargs):
        print("Start")
        result = func(*args, **kwargs)
        print("End")
        return result
    return wrapper

@start_end_decorator
def print_name():
    print('Alex')


@start_end_decorator
def add5(x):
    return x + 5

result=add5(10)
print(result)

# print_name = start_end_decorator(print_name)
print_name();

# def start_end_decorator(func):
#     @functools.wraps(func)  # This is used to preserve the metadata of the original function
#     def wrapper(*args, **kwargs):
#         print("Start")
#         result=func(*args, **kwargs)
#         print("End")
#         return result
#     return wrapper



# @start_end_decorator
# def print_name():
#     print('Alex')



# print_name = start_end_decorator(print_name)

# print_name()



# @start_end_decorator
# def add5(x):
#     return x + 5


# result=add5(10)
# print(result)


# print(help(add5))
# print(add5.__name__)    



def repatition_decorator(num_times):


    def decorator(func):  # is a function that takes a function as an argument and returns a new function that calls the original function multiple times.
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                result=func(*args, **kwargs)
                
            return result
        return wrapper
    return decorator
# # @repatition_decorator(num_times=3)


@repatition_decorator(num_times=3)
def greet(name):
    print(f'Hello, {name}!')


greet('Tom')    


# #nested decorators  

def start_end_decorator(func):

    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        print("Start")
        result=func(*args,**kwargs)
        print("End")
        return result
    return wrapper


def debug(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        args_repr= [repr(a) for a in args]  
        kwargs_repr=[f"{k}={v!r}" for k,v in kwargs.items()]
        signature=", ".join(args_repr + kwargs_repr)        
        print(f"Calling {func.__name__}({signature})")
        result=func(*args,**kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper




@debug
@start_end_decorator
def say_hello(name):

    greeting = f'Hello, {name}!'
    print(greeting)
    return greeting

say_hello('Tommy')



# #class decorators   

# class CountCalls:
#     def __init__(self, func):
#         self.func = func
#         self.call_count = 0

#     def __call__(self, *args, **kwargs):
#         self.call_count += 1
#         print(f"Call {self.call_count} of {self.func.__name__}")
#         return self.func(*args, **kwargs)




# @CountCalls
# def said_hello():
#     print("hello")