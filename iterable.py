#iterttools: product,permutations,combinations,combinations_with_replacement, accumulate, groupby and infinite iterators
from itertools import product

a= [1,2]
b= [3,4]

prod=product(a,b)
print(prod)   # this will return itertool object
print(list(prod)) #cartesian product of a and b


from itertools import permutations

a=[1,2,3]
perm=permutations(a,2)  # we can also pass the length of the permutations 
print(list(perm))


from itertools import combinations,combinations_with_replacement

a=[1,2,3,4]
comb=combinations(a,2)
print(list(comb))


comb_wr=combinations_with_replacement(a,2) # combinations with replacement returns all possible combinations of the specified length, allowing for repeated elements.
print(list(comb_wr))
