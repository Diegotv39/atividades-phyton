h = float(input("Digite a altura do reservatorio:"))
l = float(input("Diegite a largura do reservatorio:"))
c = float(input("Digite o comprimento do reservatorio:"))
cmd = float(input("Digite o consumo medio diario do reservatorio:"))
v = h * l * c
vl = v/1000
au = vl/cmd
dpc = vl/au
print(f"Consumo é de {au:.0f}, o volume em litros é {vl:.2f}")
if au < 2.0:
   print("O seu consumo é elevado")
elif au == 2.0 or au<7.0:
   print("O consumo é moderado")
elif au>7.0:
   print("O consumo é reduzido")
