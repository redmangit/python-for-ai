
# Parent Class
class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def send_prompt(self, prompt):
        print(f"{self.name} sent: {prompt}")


# Child Class 1
class RegularUser(User):

    def __init__(self, name, email):
        super().__init__(name, email)
        self.plan = "Basic"
        self.message_limit = 10


# Child Class 2
class PremiumUser(User):

    def __init__(self, name, email):
        super().__init__(name, email)
        self.plan = "Premium"
        self.message_limit = 100

    def access_advanced_features(self):
        print(f"{self.name} has access to advanced AI features.")


# Create objects (instances)
user1 = RegularUser("John Smith", "john@email.com")
user2 = PremiumUser("Mary Wilson", "mary@email.com")


# Display user information
print("USER 1")
print("Name:", user1.name)
print("Email:", user1.email)
print("Plan:", user1.plan)
print("Message Limit:", user1.message_limit)

print("\nUSER 2")
print("Name:", user2.name)
print("Email:", user2.email)
print("Plan:", user2.plan)
print("Message Limit:", user2.message_limit)


# Send prompts
print("\nCHATGPT INTERACTION")

user1.send_prompt("What is Python?")
user2.send_prompt("Explain Artificial Intelligence.")

# Premium feature
user2.access_advanced_features()
