nome_arquivo="nomes.txt"
nomes = []

for j in range(3):
    n=str(input("Digite um nome: "))
    nomes.append(n)

for nome in nomes:
    with open(nome_arquivo, "a") as arquivo:
        arquivo.write(f"{nome}\n")