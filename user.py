class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_profile(self):
        print("User Name:", self.name)
        print("Email:", self.email)
