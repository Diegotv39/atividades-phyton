lista = []
while True:
    s = input("Difite uma palavar(digite 0 para sair): ")
    if s == "0":
        break
    lista.append(s)
    print(lista)
t = input("Qual das palavras você deseja cortar quntas vezes aparece: ")
quant = lista.count(t)
print(f"essa palavra aparece {quant} vezes")