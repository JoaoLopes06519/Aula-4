destino = str(input("Qual é o destino da viagem?"))

distancia = int(input("Qual é a distância até" + destino + "em Km?"))

consumomediodocarro = int(input("Quantos litros gasta por 100 Km?"))

litrosgastos = consumomediodocarro * 100

precodocombustivel = int(input("Qual é o preço do combustível abastecido?"))

precodocombustivel = litrosgastos * 2
print("Gastou",precodocombustivel,"€ em combustível")

noitesnohotel = int(input("Quantas noites vai passar no hotel?"))

precopornoite = int(input("Qual é o preço por dia em €?"))

print("Destino:", destino)
print("Distância:", distancia)
print("Preço do combustível:", precodocombustivel)
print("Consumo médio do carro:", litrosgastos)
print("Noites no hotel:", noitesnohotel)
print("Preço por noite:", precopornoite)