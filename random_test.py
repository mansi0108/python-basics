import random

a= random.uniform(1,10)
print(a)

#  seed in random module
# what is seed in random module ? --> It is a value that initializes the random number generator. Using the same seed will produce the same sequence of random numbers.

random.seed(42)
b = random.uniform(1,10)
print(b)

random.seed(42)
c = random.uniform(1,10)
print(c)


# use numpy for random number generation
import numpy as np

np = np.random.randint(0, 10, (3,3))
print(np)
