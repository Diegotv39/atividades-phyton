vog = ["A", "E", "I", "O", "U"]
soma = 0 
a = str(input("digite uma frase : ")). upper()
for letras in a:
    if letras in vog:
        soma = soma + 1
print(f"sua frase tem {soma} vogais")