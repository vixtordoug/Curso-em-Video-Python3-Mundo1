print("{:=^50}".format(""))
print("{:^50}".format("ATUALIZAÇÃO SALARIAL"))
print("{:=^50}".format(""))

sal=float(input("Digite o salário: R$ "))

if sal>1250:    
    print("O aumento foi de 10%, o salário ficou R${:.2f}".format(sal*1.10))
else:
    print("O aumento foi de 15%, o salário ficou R${:.2f}".format(sal*1.15))

print("\n{:=^50}".format("FIM"))