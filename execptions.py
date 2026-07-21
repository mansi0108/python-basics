#errors and exceptions


try:
    a=5/0
except Exception as e:
    print('error:',e)


try:
    a=5/1
    b= a+'1'
except ZeroDivisionError as e:
    print('error:',e)
except TypeError as e:
    print('error:',e)


# class valueTooHighError(Exception):
# class → Used to create a new class.
# valueTooHighError → The name of your custom exception.
# (Exception) → It inherits from Python's built-in Exception class.
class valueTooHighError(Exception):
    pass


# __init__ method is a special method in Python classes. It is called when an instance (object) of the class is created. 
# It allows you to initialize the attributes of the object with specific values.
# it's always take self as the first parameter, which refers to the instance of the class being created.
# self parameter is used to access the attributes and methods of the class within its own methods.

class valueTooLowError(Exception):
    
    def __init__(self, message, value):
        self.message = message
        self.value = value






def test_value(x):
    if x> 100:
        raise valueTooHighError('value is too high')
    if x< 5:
        raise valueTooLowError('value is too low ',x)
    
try:
    test_value(20)
except valueTooHighError as e:
    print('error:',e)

except valueTooLowError as e:
    print('error:',e.message)
    print('value:',e.value)


