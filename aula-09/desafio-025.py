print("{:=^50}".format(""))
print("{:^50}".format("LENDO SEU NOME"))
print("{:=^50}\n".format(""))

nome=str(input("Digite seu nome completo: ")).upper().split()
cont=len(nome)
aux=False
x=0

while x<cont:
    if nome[x]=="SILVA":
        aux=True
    x=x+1

if aux:
        print('Seu nome tem "Silva"')
else:
     print('Seu nome não tem "Silva"')
print("\n{:=^50}".format("FIM"))