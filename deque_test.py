from collections import deque

d=  deque()

d.append(1)
d.append(2)


d.appendleft(3)

print(d)

d.extend([4,5,6])
print(d)

d.extendleft([9,10])
print(d)
d.rotate(-1)  # all rotate one place to the left 
print(d)