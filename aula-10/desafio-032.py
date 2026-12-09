print("{:=^50}".format(""))
print("{:^50}".format("ANO BISSEXTO"))
print("{:=^50}".format(""))
ano=int(input("\nDigite o ano: "))
anoTeste=str(ano)
bissexto=False

if anoTeste[len(anoTeste)-1]=="0" and anoTeste[len(anoTeste)-2]=="0":
    if ano%400==0:
        print("É ano bissexto")
    else:
        print("Não é ano bissexto")
else:
    if ano%4==0:
        print("É ano bissexto")
    else:
        print("Não é ano bissexto")
print("\n{:=^50}".format("FIM"))