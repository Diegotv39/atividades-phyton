vogais = ["A", "E", "I", "O", "U"]
consoante = ["B", "C", "D", "F", "G", "H", "I", "J", "K", "L", "M", "N", "P", "Q", "R", "S","T", "V", "W", "X", "Y", "Z"]
algo = str(input("Digite uma letra ou simbulo qualquer :").upper())
if algo in vogais:
    print("sua letra é uma vogal")
elif algo in consoante:
    print("sua letra é uma consoante")
else:
    print("sua letra nao é uma vogal e nem consoante, entao provavelmente é um simbolo")
