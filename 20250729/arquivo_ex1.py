nome_do_arquivo="20250729\\exemplo.txt"
with open(nome_do_arquivo,"w")as arquivo:
    arquivo.write("hello,sesi!\n")
    arquivo.write("segunda linha de texto.\n")


with open(nome_do_arquivo,"a")as arquivo:
        arquivo.write("linha adicionada ao final do arquivo.\n")



with open(nome_do_arquivo,"r")as arquivo:
      conteudo=arquivo.read()
      print(conteudo)