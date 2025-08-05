nome_arquivo= "nomes.txt"
copia="copia.txt"
with open(nome_arquivo, "r")as arquivo:
    conte=arquivo.read()
with open(copia, "a")as cop:
    cop.write(conte)