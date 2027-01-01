class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class OpenAIClient:
    def __init__(self, model):
        self.model = model

    def generate_response(self, prompt):
        response = f"Generating response using {self.model}: {prompt}"
        return response


# Create user objects
user1 = User("John Smith", "john@email.com")
user2 = User("Mary Wilson", "mary@email.com")

# Create API client objects
client1 = OpenAIClient("GPT-6")
client2 = OpenAIClient("GPT-5.6")


# Generate responses
print(user1.name)
print(client1.generate_response("What is Python?"))

print(user2.name)
print(client2.generate_response("Explain artificial intelligence."))