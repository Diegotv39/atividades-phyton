lista={}
while True:
    nome=input("Digite o nome da pessoa(digite fim para sair): ")
    if nome == 'fim':
        break
    telefone = str(input("digite o numero de telefone: "))
    mail=str(input("digite o e-mail: "))
    lista[nome]=[telefone,mail]
for nome, (telefone, mail) in lista.items():
    print(f"NOME: {nome}| TELEFONE: {telefone}| E-MAIL: {mail}")