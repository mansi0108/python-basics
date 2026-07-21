import json

person={
    "age": 30,
    "city": "New York",
    "name": "John",
    "hasCar": True,
    "hasPet": False,
    "address": {
        "street": "123 Main St",
        "zip": "10001"
    },
    "hobbies": ["reading", "traveling", "swimming"]

}

person_json=json.dumps(person)
print(person_json)  


with open('person.json', 'w') as f:

    json.dump(person, f, indent=4, sort_keys=True)

person = json.loads(person_json)
print(person)

with open('person.json', 'r') as f:
    person = json.load(f)
    print(person)


class User:
    def __init__(self, name,age):
        self.name = name
        self.age = age  

user = User('Max',27)


def encode_user(o):
    if isinstance(o, User):
        return o.__dict__

    else:
        raise TypeError("Type not serializable")
user_json=json.dumps(user, default=encode_user)
print(user_json)