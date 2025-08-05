supermercado = {}
for i in range(3):
    fruta=input('digite o nome da fruta: ')
    preço=float(input('digite o valor da fruta: '))
    supermercado[fruta]=preço
for fruta,preço in supermercado.items():
    print(f"a {fruta} custa R$ {preço}")