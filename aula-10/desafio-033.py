print("{:=^50}".format(""))
print("{:^50}".format("MAIOR E MENOR"))
print("{:=^50}".format(""))

aux=0
num=[]
maior=float()
menor=float()

while aux<3:
    num.append(float(input("Digite o número {} de 3: ".format(aux+1))))
    if aux==0:
        maior=num[aux]
        menor=num[aux]
    else:
        if num[aux]>num[aux-1]:
            maior=num[aux]
        if num[aux]<num[aux-1]:
            menor=num[aux]
    aux+=1

print("\nResposta:")
print("Maior: {}".format(maior))
print("Menor: {}".format(menor))

print("\n{:=^50}".format("FIM"))
    