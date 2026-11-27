# Demonstração do uso de funções...
def APRESENTAR(nome, altura, idade):
    print(f"Meu nome é {nome}.")
    print(f"A minha altura é {altura} metros.")
    print(f"A minha idade é {idade} anos.")
def CONFERIR(idade):
    if idade >= 18:
        print("Vocé é maior de idade!")
    else:
        print("Você é menor de idade!")

MyName = input("Digite o seu nome: ")
MyHeight = float(input("Digite a sua altura: "))
MyAge = int(input("Digite a sua idade: "))

# Evocando as funções...
APRESENTAR(MyName, MyHeight, MyAge)
CONFERIR(MyAge)
