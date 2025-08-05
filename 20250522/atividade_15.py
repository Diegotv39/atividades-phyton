idade=int(input("qual sua idade:")) 
tem_carteira=str(input("voce tem carteira:"))
possui_veiculo=str(input("possui veiculo:"))
nome=str(input("qual seu nome:"))
if idade >=18:
  if tem_carteira=="sim":
    if possui_veiculo== "sim":
     print("pode dirigir")
    else:
     print("voce nao tem veiculo")
  else:
    print("voce nao tem carteira")
else:
    print("muito jovem para dirigir")