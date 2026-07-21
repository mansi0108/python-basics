#create cutsom context manager
# context manager : 
#  it is the use for handle the resource management.
class ManagedFile:

    def __init__(self,filename):
        self.filename=filename
        
    #enter method will ececute when we use  with statement
    def __enter__(self): 
        print("enter")
        self.file=open(self.filename,'w')
        return self.file
    
    #exit method will execute when we exit the with statement
    def __exit__(self,exc_type,exc_value,traceback):
        #close the file
        #exec_type,exc_value,traceback are used to handle exceptions

        if exc_type is not None:  
            print("Exception type:", exc_type)
            print("Exception value:", exc_value)
            print("Traceback:", traceback)

        if self.file:
            self.file.close()
            print('exec:',exc_type,exc_value,traceback),
            print("exit")


        return True # Returning True suppresses the exception

with ManagedFile('notes.txt') as f:
    print("start file writing...")
    f.write("Hey dear, Mansi this side")
    #makeing condition to raise execption
    f.somemethod()

    # print(f.read())  # This will raise an error since the file is opened in write mode
        



# from contextlib import contextmanager

# @contextmanager
# def open_managed_file(filename):
#     f=open(filename, 'w')
#     try:
#         yield f
#     finally:
#         f.close()
#         print("File closed")


# with open_managed_file('notex.txt') as f:
#     f.write('some toooooooooooooo')

from contextlib import contextmanager

@contextmanager
def open_file(filename):
    f=open(filename, 'w')
    try:
        yield f
    finally:
        f.close()
        print('file close')

with open_file('note.txt') as f:
    f.write('something is wrong')
    