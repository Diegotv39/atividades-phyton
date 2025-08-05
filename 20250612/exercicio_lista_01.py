lista = []
soma = 0
mult = 1
menor = 999999
maior = 0
while True:
    n = int(input("Digite um numero(digite 0 para sair): "))
    if n == 0:
        break
    lista.append(n)
    soma += n
    mult *= n
    if n > maior:
        maior = n
    if n < menor:
        menor = n
print(f"A lista é {lista}")
print(f"A soma da lista é {soma}")
print(f"A multiplicação da lita é {mult}")
print(f"o numero menor é {menor} o maior é {maior}")

    
    