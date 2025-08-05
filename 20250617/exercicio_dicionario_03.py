boletim = {}
soma=0
media=0
for i in range(3):
    nome=input('digite o nome do(a) aluno(a): ')
    notas=float(input('digite o valor da nota: '))
    boletim[nome]=notas
    soma=soma+notas
for nome,notas in boletim.items():
    print(f"o {nome} esta com {notas} na materia")
media=soma/3
print(f'a media da turma é {media:.2f}')