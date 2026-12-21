class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("Woof woof")

class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number

owner1 = Owner("Judy", "12 Springfiled Drive, SF", "223-555")
owner2 = Owner("Sam", "123 downtown, NY", "777-999")

dog1 = Dog("Milo", "Scottish Terrier", owner1)
dog2 = Dog("Freya", "Greyhound", owner2)

print(dog2.name)
print(dog2.owner.name)
print(dog2.owner.phone_number)

