from curses import wrapper
import functools 
def start_end_decorator(func):

    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        print("start")
        result  = func(*args,**kwargs)
        print("end")
        return result

    return wrapper
 


# @start_end_decorator
# def add5(x):
#     return x*5

# add5(2)

# def repeat(num_times):

#     def decorator_repeat(func):
#         @functools.wraps(func)
#         def wrapper(*args,**kwargs):
#             for _ in range(num_times):
#                 result = func(*args,**kwargs)
#             return result
#         return wrapper
#     return decorator_repeat


# @repeat(num_times=3)
# def greet(name):
#     print(f"helo {name}")

# greet("akshar")
