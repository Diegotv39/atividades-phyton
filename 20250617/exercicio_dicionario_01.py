verygood = {"carro": "car", "comida": "food", "livro": "book", "amigo": "friend", "casa": "house"}
palavra = input('digite uma palavra para traduzir: ')
if palavra in verygood:
    print(f"oa palavra é {palavra} e sua traduçao é {verygood[palavra]}")
else:
    print(f"palavra invalida")