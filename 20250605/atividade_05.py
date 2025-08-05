agecont = 0
agecont2 = 0
while True:
    for i in range (1,6):
        female = int(input("quantas mulheres tem na casa : "))
        male = int(input("quantos homens tem na casa : "))
        for j in range (female):
            agef = int(input("qual é a idade das mulheres : "))
            agecont = agecont + agef
        for k in range  (male):
            agen = int(input("quaç é a idade das mulheres : "))
            agecont2 = agecont2 + agen
        idmf = agecont/female
        idmm = agecont2/ male
        admg = (agef + agen) / male + female
        print(f"a media de idade das mulheres é de {idmf} dos homens foram {idmm} e do total do grupo é de {admg}")
    break