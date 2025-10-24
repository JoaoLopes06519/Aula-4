comprimento = int(input("Qual é o comprimento da parede?"))
largura = int(input("Qual é a largura da parede?"))

áreadaparede = comprimento * largura


litros = áreadaparede / 2

print("São necessários", litros, "litros para pintar a parede toda")

preco = litros * 15

print("A área da parede:", áreadaparede,"O valor para pintar é: ", preco)
