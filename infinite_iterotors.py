from itertools import count, cycle ,repeat

a=[1,2,3]
for i in cycle(a):    #this will cycle again and again util  exit condiiton is passed
    print(i)    

for i  in repeat(1,4):   # this will kepp reapting 1 until exit condition is passed, second argument is how many time you want to repeat
    print(i)         


for i in count(10):
    print(i)
    if i ==15:
        break

