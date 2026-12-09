print("{:=^50}".format(""))
print("{:^50}".format("VERIFICANDO VELOCIDADE"))
print("{:=^50}\n".format(""))

vel=float(input("Digite a velocidade: R$ "))
multa=0

if vel>80:
    multa=(vel-80)*7
    print("Você foi multado em R${:.2f}".format(multa))
else:
    print("Velocidade normal.")
    
print("\n{:=^50}\n".format(""))
