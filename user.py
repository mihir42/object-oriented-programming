from datetime import datetime

class User:
    def __init__(self, name, mail, password):
        self.name = name
        self._email = mail
        self.password = password

    def get_email(self):
        print(f"email was accessed at {datetime.now()}")
        return self._email

    def set_email(self, new_email):
        if '@' in new_email:
            self._email = new_email

    def say_hi(self, user):
        print(f"{self.name} says hi to {user.name}.")

user1 = User("Zosia", "zosia@icloud.com", "123")
user2 = User("Carol", "Carol@outlook.com", "abc")

user2.set_email("sturka@gmail.com")
print(user2.get_email())

user1.say_hi(user2)

