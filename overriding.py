class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def send_prompt(self, prompt):
        print(f"{self.name} sent: {prompt}")


# Child Class 1
class RegularUser(User):

    def send_prompt(self, prompt):
        print(f"Basic plan - {self.name}: {prompt}")


# Child Class 2
class PremiumUser(User):

    def send_prompt(self, prompt):
        print(f"Premium plan - {self.name}: {prompt}")
        print("Using advanced AI features...")


# Create objects
user1 = RegularUser("John Smith", "john@email.com")
user2 = PremiumUser("Mary Wilson", "mary@email.com")


# Call the overridden methods
user1.send_prompt("What is Python?")
user2.send_prompt("Explain Artificial Intelligence.")