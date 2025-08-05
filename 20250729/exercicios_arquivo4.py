arquivo="boletim.txt"
nome_e_notas={}
while True:
    n=str(input("Digite o nome do aluno(Digite SAIR para sair): ")).upper()
    if (n =="SAIR"):
        break
    no=float(input("Digite a nota do aluno: "))
    with open(arquivo, "a")as cop:
        cop.write(f"O aluno e {n} e sua nota e {no}\n")