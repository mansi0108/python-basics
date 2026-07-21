from itertools import groupby

def samller_than_3(x):
    return x<3


a= [1,2,3,4]
group_obj=groupby(a,key=samller_than_3)

print(group_obj)

for key ,value in group_obj:
    print(key,list(value))



persons= [{'name':'Tim','age':25},{'name':'Dan','age':25},
          {'name':'Lisa','age':27},{'name':'claire','age':28}]


group_obj = groupby(persons,key=lambda x:x['age'])
for key, value in group_obj:
    print(key,list(value))


car = [{'make':'honda','model':'civic'},{'make':'honda','model':'accord'},
       {'make':'toyota','model':'camry'},{'make':'toyota','model':'corolla'}]

def get_make(car):
    return car['make']

# lamda fn = lambda car: car['make']

group_obj = groupby(car,key=get_make)
for key, value in group_obj:
    print(key,list(value))