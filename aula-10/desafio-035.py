print("{:=^50}".format(""))
print("{:^50}".format("VERIFICADOR DE TRIÂNGULOS"))
print("{:=^50}".format(""))

aux=0
retas=[]
retaretaMaior=float()
retasMenores=[]
somaRetas=0

while aux<3:
    retas.append(float(input("Digite comprimento da {}ª reta: ".format(aux+1))))
    if aux==0:
        retaMaior=retas[aux]
    else:
        if retas[aux]>retas[aux-1]:
            retaMaior=retas[aux]
    somaRetas=somaRetas+retas[aux]
    aux+=1

print("\nResposta: ")
if (somaRetas-retaMaior)>retaMaior:
    print("Pode ser formado um triângulo")
    print("A maior reta ({}) é menor que a soma das outras retas ({})".format(retaMaior, (somaRetas-retaMaior)))
else:
    print("Não pode ser formado um triângulo")
    print("A maior reta ({}) é maior ou igual a soma das outras retas ({})".format(retaMaior, (somaRetas-retaMaior)))
    


print("\n{:=^50}".format("FIM"))