company_name = "Meta" # Global variable

def greet(name):
    company_name = "Facebook" # Local variable
    return f"Olá {name}, bem-vindo ao {company_name}!"

message = greet("Fernando") # Output: Olá Fernando, bem-vindo ao Facebook!
print(message)

print(f"{company_name} - Todos os direitos reservados.") 