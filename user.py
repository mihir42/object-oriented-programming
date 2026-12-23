from datetime import datetime

class User:
    
    user_count = 0

    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password
        User.user_count += 1

    def display_user(self):
        return f"Username: {self.username}\nEmail: {self._email}"

    @property
    def email(self):
        print("Email accessed")
        return self._email

    @email.setter
    def email(self, new_email):
        if '@' in new_email:
            self._email = new_email


user1 = User("Zosia", "zosia1@gmail.com", "123")
user2 =User("Carol", "carol@outlook.com", "abc")

user1.email = "zosia2@gmail.com"
print(user1.email)

print(User.user_count)
print(User.display_user(user2))

