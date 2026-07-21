# #collections : counter, namedtuple, OrderdDict , defaultdict , deque

# from collections import Counter

# #counter is a container that stores the elemenmt as dictionary keys and their counts as dictionary values . 

# a = "aaaaaabbbbbccccc"

# my_counter = Counter(a)
# print(my_counter)

# # most_common() method will return the most common elements in the counter object.
# # return format : [(element, count), (element, count), ...]
# print(my_counter.most_common(1))

# print(my_counter.most_common(2))


# print(my_counter.elements())  # this will return iterable

# print(list(my_counter.elements()))





# from collections import namedtuple

# it's not necessary to have same class name and variable name but it's good practice to have same name for class and variable name.
# Point = namedtuple('Value','x,y')    #this will create class Value with x and y

# Point = namedtuple('Point','x,y')    #this will create class Point with x and y
# pt= Point(1,-4)
# print(pt)  # this will print the values of x and y in tuple format
# print(Point)

# print(pt.x,pt.y)
# print(type(pt).__name__)




# from collections import OrderedDict

# # # this is useful in older version of python . ordereddict remember the order the way elemet instred but after python 3.7 normal dictionary has also the capability of remember order

# ordered_dict= OrderedDict()

# ordered_dict['b']=2
# ordered_dict['c']=3
# ordered_dict['d']=4
# ordered_dict['a']=1
# print(ordered_dict)


# # now in python 3.7 dictinory by defualt remember the oder. 

# defaultDict is a subclass of the built-in dict class. It overrides one method and adds one writable instance variable.
#  The remaining functionality is the same as for the dict class.

# default factory (int) is only used when a key is missing. It does not restrict what values you can assign.

# from collections import defaultdict

# default_dict = defaultdict(float)  # float is the default factory function that returns 0.0
# default_dict['a'] = 'mansi' 
# default_dict['b'] = 2
# print(default_dict['a'])  # Output: 'mansi'
# print(default_dict['c'])  # Output: 0.0 (default value for float)
# print(default_dict)  # Output: defaultdict(<class 'float'>, {'a': 'mansi', 'b': 2, 'c': 0.0})


# d = defaultdict(int)

# d["a"] = 10
# d["b"] = 20

# # All these methods (keys(), values(), items(), len()) come from the dict class.

# print(d.keys())
# print(d.values())
# print(d.items())
# print(len(d))


# dd = {}

# # print(dd["x"]) # This will raise a KeyError because "x" is not present in the dictionary.

# print(d['x']) # but if we use defaultdict, it will not raise an error and will return the default value for the missing key.
# # so it's overriding the default behavior of the dict class.


# # add one writable instance variable.

# print(d.default_factory) #It is called writable because you can change it after creating the dictionary.

# d.default_factory = list

# print(d.default_factory)

# # now missing keys will return an empty list instead of 0.
# print(d['y'])  # Output: [] (default value for list)




#deque is a double-ended queue that allows you to append and pop elements from both ends efficiently.

from collections import deque
dq = deque()
dq.append(1)
dq.appendleft(2)
print(dq)

dq.pop()
print(dq)

dq.appendleft((3,4,5))
print(dq)
dq.popleft()
dq.pop()
print(dq)
dq.extend([1,2,3])
print(dq)
dq.extendleft([6,7,8])
print(dq)

dq.rotate(2)  # rotate the deque to the right by 2
print(dq)

dq.rotate(-2)  # rotate the deque to the left by 2
print(dq)
