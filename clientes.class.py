class clientes:
    def __init__(self, nome, cidade):
        self.nome = nome
        self.cidade = cidade

cliente1 = clientes("Marcelo", "Porto Alegre")
cliente2 = clientes("Daniel", "Curitiba")

print(cliente1.nome, cliente1.cidade)
print(cliente2.nome, cliente2.cidade)